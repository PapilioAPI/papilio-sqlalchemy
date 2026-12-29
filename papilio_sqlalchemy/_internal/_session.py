from datetime import datetime
from types import TracebackType
from typing import Any, TypedDict

from ..engine._native import AsyncSession as NativeAsyncSession
from ._native import SessionTransactionOrigin, current_timestamp, literal, select

_PING = select(literal(1))
_NOW = select(current_timestamp())


class SessionOptions(TypedDict, total=False):
    """Options for the application's async session factory."""

    autoflush: bool
    autobegin: bool
    expire_on_commit: bool
    autocommit: bool
    commit_on_success: bool
    close_resets_only: bool
    info: dict[str, object]


class AsyncSession(NativeAsyncSession):
    """A native async session with database health and time queries."""

    def __init__(
        self, *args: Any, commit_on_success: bool = False, **kwargs: Any
    ) -> None:
        super().__init__(*args, **kwargs)
        self.commit_on_success = commit_on_success

    async def __aexit__(
        self,
        type_: type[BaseException] | None,
        value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        try:
            if type_ is None and self.commit_on_success:
                await self._commit_implicit()
        finally:
            await super().__aexit__(type_, value, traceback)

    async def _commit_implicit(self) -> None:
        # A manual commit or rollback ends the transaction. Only work started
        # after that boundary can still be pending at scope exit.
        root = self.sync_session.get_transaction()
        if root is None or root.origin is not SessionTransactionOrigin.AUTOBEGIN:
            return
        if root.is_active and not self.in_nested_transaction():
            await self.commit()

    async def ping(self) -> bool:
        """Check that the database responds through this session."""
        value = await self.scalar(_PING)
        return value == 1

    async def now(self) -> datetime:
        """Read the database's current timestamp through this session."""
        result = await self.execute(_NOW)
        return result.scalar_one()
