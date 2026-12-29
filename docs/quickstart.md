# SQLite

## Quickstart

Use Python 3.13 or later. Follow the [source installation instructions](../README.md#install-from-source), then add the SQLite driver. The example uses an
in-memory SQLite database.

```sh
python -m pip install aiosqlite
```

Save the following as `orders.py`.

```python
from asyncio import run

from papilio_sqlalchemy import Engine
from papilio_sqlalchemy.dialects import sqlite
from papilio_sqlalchemy.orm import Mapped, Model, col


class Order(Model):
    __tablename__ = "orders"

    id: Mapped[int] = col.Int(primary_key=True)
    paid: Mapped[bool] = col.Bool()


class Orders(sqlite.IdRepo[Order]):
    pass


async def main() -> None:
    async with Engine("sqlite+aiosqlite://") as engine:
        async with engine.native.begin() as connection:
            await connection.run_sync(Model.metadata.create_all)

        async with engine.session_factory.begin() as db:
            orders = Orders(db)
            created = await orders.create(Order(paid=False))
            await orders.update_by_id(created.id, Order(paid=True))
            order = await orders.get_by_id(created.id)
            assert order is not None
            print(order.id, order.paid)


if __name__ == "__main__":
    run(main())
```

Running `python orders.py` prints `1 True`. The async session context owns the
transaction and commits on successful exit.

1. `Engine` owns the connection pool and creates sessions from it. The outer
   context closes the engine when the application exits.
2. `Model` declares a table. The `id` and `paid` annotations describe the values
   read back as Python objects.
3. `Orders(db)` borrows the session. `sqlite.IdRepo` returns the inserted row,
   including its generated ID. `Order(paid=True)` supplies only the field to update.

Continue with the [SQLAlchemy guide](sqlalchemy.md) to share a transaction
across service calls or the [migrations guide](migrations.md) to store persistent
data across runs.

## Session lifetime

The default is explicit commit. A successful exit can commit an implicit transaction when the factory opts in.

```python
from papilio_sqlalchemy import Engine

engine = Engine("sqlite+aiosqlite://", session_options={"autocommit": True})
```

The factory also accepts the original `commit_on_success` spelling. Use one spelling per factory. This policy leaves the driver's isolation level unchanged. It makes one decision on scope exit, so a series of writes can still roll back together.

Use one `async with engine.session() as db` scope per unit of work. An exception leaving that scope discards uncommitted changes. A successful exit commits an active implicit transaction. An explicit `begin()` or savepoint remains the caller’s responsibility. A manual commit cannot be undone by a later exception. A statement after a manual rollback or commit can start another implicit transaction.

## Assigned values and SQL NULL

`Message().asrow()` omits an untouched attribute. `Message(note=None).asrow()` includes the explicit null. Repositories use these assigned values for inserts and patches. The dictionary is live.

SQLAlchemy’s native `session.add()` can omit a null-valued column with a server default. When an explicit null must override that default, opt in on that column.

```python
from papilio_sqlalchemy.orm import Mapped, col, types

note: Mapped[str | None] = col.Field(
    types.Text().evaluates_none(), nullable=True, server_default="pending"
)
```

## Character columns

Use `col.Char(16)` with a string-valued Python enum or a string literal annotation. Both use a regular VARCHAR. The annotation is read when defining the model. Literal introduces no value check. Enum members use their values on write and are decoded on read. Stored values must have corresponding members to load as enums. No database ENUM or CHECK is created. Use the existing `col.Enum` when you need the native enum options.
