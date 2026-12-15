from collections.abc import Sequence
from types import get_original_bases
from typing import Any, cast, get_args, get_origin

from .._internal._native import ColumnElement, InstrumentedAttribute, select
from ..orm import Model
from ._query import QueryRepo

type ColumnRef = ColumnElement[Any] | InstrumentedAttribute[Any]


class ModelRepo[T: Model](QueryRepo):
    model: type[T]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        for base in get_original_bases(cls):
            origin: object = get_origin(base)
            if not isinstance(origin, type) or not issubclass(origin, ModelRepo):
                continue
            args: tuple[object, ...] = get_args(base)
            if len(args) == 1:
                model = args[0]
                if isinstance(model, type) and issubclass(model, Model):
                    cls.model = cast(type[T], model)
                    break

    async def get_by_key(self, key: ColumnRef, value: object) -> T | None:
        statement = select(self.model).where(key == value)
        result = await self.db.execute(statement)
        return result.scalar_one_or_none()

    async def get_by_keys(self, key: ColumnRef, keys: Sequence[object]) -> Sequence[T]:
        predicate = key.in_(keys)
        statement = select(self.model).where(predicate)
        result = await self.db.scalars(statement)
        return result.all()
