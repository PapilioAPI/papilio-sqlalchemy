from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from ..engine._native import AsyncSession
from ._binding import current_session
from ._native import AsyncSessionTransaction, CancelScope, SessionTransactionOrigin


@asynccontextmanager
async def atomic() -> AsyncGenerator[AsyncSession]:
    """Begin or join an explicit transaction on the current session."""
    db = current_session()
    root = db.sync_session.get_transaction()
    if root is not None and root.origin is SessionTransactionOrigin.BEGIN:
        yield db
        return

    transaction = db.begin()
    async with _transaction(transaction):
        yield db


@asynccontextmanager
async def begin_nested() -> AsyncGenerator[AsyncSession]:
    """Open a savepoint in the current session's active transaction."""
    db = current_session()
    if not db.in_transaction():
        raise RuntimeError("begin_nested requires an active transaction.")
    savepoint = db.begin_nested()
    async with _transaction(savepoint):
        yield db


@asynccontextmanager
async def _transaction(transaction: AsyncSessionTransaction) -> AsyncGenerator[None]:
    await transaction.__aenter__()
    try:
        yield
    except BaseException as error:
        # A cancelled AnyIO scope continues to cancel each await during rollback.
        with CancelScope(shield=True):
            error_type = type(error)
            await transaction.__aexit__(error_type, error, error.__traceback__)
        raise
    else:
        await transaction.__aexit__(None, None, None)
