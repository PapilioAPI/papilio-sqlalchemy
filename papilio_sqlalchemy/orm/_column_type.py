from collections.abc import Callable
from enum import Enum
from inspect import get_annotations
from types import UnionType
from typing import (
    Any,
    ForwardRef,
    Literal,
    Union,
    Unpack,
    cast,
    get_args,
    get_origin,
    overload,
)

from typing_extensions import evaluate_forward_ref

from ._native import Mapped, MappedColumn, SchemaEventTarget, mapped_column, types
from ._options import ColumnOptions


class ColumnType[T]:
    """Adapt a native type constructor to a mapped column declaration."""

    def __init__(
        self, constructor: Callable[..., types.TypeEngine[T]], *type_keywords: str
    ) -> None:
        self._constructor = constructor
        self._type_keywords = type_keywords

    @overload
    def __call__(
        self,
        *type_args: object,
        nullable: Literal[False] = False,
        **options: Unpack[ColumnOptions[T | None]],
    ) -> Mapped[T]: ...

    @overload
    def __call__(
        self,
        *type_args: object,
        nullable: bool,
        **options: Unpack[ColumnOptions[T | None]],
    ) -> Mapped[T | None]: ...

    def __call__(
        self,
        *type_args: object,
        nullable: bool = False,
        **options: Unpack[ColumnOptions[T | None]],
    ) -> Mapped[T | None]:
        constructor_args: list[object] = []
        constraints: list[SchemaEventTarget] = []
        for arg in type_args:
            # A native enum can be an ARRAY item type and a schema event target.
            if isinstance(arg, SchemaEventTarget) and not isinstance(
                arg, types.TypeEngine
            ):
                constraints.append(arg)
            else:
                constructor_args.append(arg)

        column_options = cast("dict[str, Any]", options)
        type_args_by_name = {
            name: column_options.pop(name)
            for name in self._type_keywords
            if name in column_options
        }
        data_type = self._constructor(*constructor_args, **type_args_by_name)
        column = mapped_column(
            data_type, *constraints, nullable=nullable, **column_options
        )
        return cast(Mapped[T | None], column)


def _values(members: type[Enum]) -> list[str]:
    return [member.value for member in members]


def bind_strings(model: type) -> None:
    """Resolve plain string columns once, before SQLAlchemy builds the mapper."""
    for name, hint in get_annotations(model).items():
        field: MappedColumn[Any] | None = vars(model).get(name)
        if not isinstance(field, MappedColumn):
            continue
        column = field.column
        string = column.type
        if type(string) is not types.String:
            continue
        if isinstance(hint, str):
            hint = evaluate_forward_ref(ForwardRef(hint), owner=model)
        if get_origin(hint) is not Mapped:
            continue
        (value,) = get_args(hint)
        if get_origin(value) in (UnionType, Union):
            options = get_args(value)
            if len(options) == 2 and type(None) in options:
                value = options[1] if options[0] is type(None) else options[0]
        if isinstance(value, type) and issubclass(value, Enum):
            enum = types.Enum(
                value,
                native_enum=False,
                length=string.length,
                values_callable=_values,
            )
            enum.collation = string.collation
            enum.should_evaluate_none = string.should_evaluate_none
            column.type = enum
