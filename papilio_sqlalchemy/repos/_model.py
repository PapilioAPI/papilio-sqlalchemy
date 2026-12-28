from collections.abc import Sequence
from typing import Any, cast

from .._internal._native import ColumnElement, CursorResult, delete, insert
from .._internal._options import PRESERVE_ROWCOUNT, RENDER_NULLS
from .._internal.queries import update_stmt
from ..orm import Model
from ._base import ColumnRef, ModelRepo


class Repo[T: Model](ModelRepo[T]):
    """Execute portable writes. Updates and deletes report native row counts."""

    async def create(self, row: T) -> int:
        record = row.asrow()
        stmt = insert(self.model).values(record)
        result = await self.db.execute(stmt, execution_options=PRESERVE_ROWCOUNT)
        return cast(CursorResult[Any], result).rowcount

    async def create_many(self, rows: Sequence[T]) -> int:
        """Return the number of input rows sent by a successful bulk insert."""
        if rows:
            statement = insert(self.model)
            await self.db.execute(
                statement, [row.asrow() for row in rows], execution_options=RENDER_NULLS
            )
        return len(rows)

    async def update_where(self, condition: ColumnElement[bool], change: T) -> int:
        statement = update_stmt(self.model, condition, change)
        result = await self.db.execute(statement)
        return cast(CursorResult[Any], result).rowcount

    async def update_by_key(self, key: ColumnRef, value: object, change: T) -> int:
        count = await self.update_where(key == value, change)
        return count

    async def update_by_keys(
        self, key: ColumnRef, keys: Sequence[object], change: T
    ) -> int:
        predicate = key.in_(keys)
        count = await self.update_where(predicate, change)
        return count

    async def delete_where(self, condition: ColumnElement[bool]) -> int:
        stmt = delete(self.model).where(condition)
        result = await self.db.execute(stmt)
        return cast(CursorResult[Any], result).rowcount

    async def delete_by_key(self, key: ColumnRef, value: object) -> int:
        count = await self.delete_where(key == value)
        return count

    async def delete_by_keys(self, key: ColumnRef, keys: Sequence[object]) -> int:
        predicate = key.in_(keys)
        count = await self.delete_where(predicate)
        return count
