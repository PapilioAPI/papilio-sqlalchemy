<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio SQLAlchemy">
  </picture>
  <h1>Papilio SQLAlchemy</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-sqlalchemy/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-sqlalchemy?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-sqlalchemy/"><img alt="Python 3.13+" src="https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Build typed repositories on asynchronous sessions. Use native SQL expressions, dialect-specific bulk operations, transactions and optional Alembic migrations.

Use Mapped annotations to type character columns. Configure commit_on_success per session factory or call commit and rollback explicitly.

## Installation

```sh
python -m pip install papilio-sqlalchemy aiosqlite
```

## Quickstart

Create an order in SQLite, mark it paid and read it in the same session. The output is 1 True. The transaction commits on normal exit.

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

Both columns use `VARCHAR(16)`. Literal narrows the static type. The enum stores its string value and reads back as a member. [Session lifetime and SQL NULL](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/quickstart.md#session-lifetime).

## Optional features

`alembic`, `dishka`, `geo`, `pgvector`

```sh
python -m pip install "papilio-sqlalchemy[alembic]"
```

## Guides

- [SQLAlchemy migrations](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/migrations.md)
- [SQLite and transaction settings](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/quickstart.md)
- [Async drivers and connection URLs](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/databases.md)
- [Build a feature with SQLAlchemy](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/sqlalchemy.md)

## Related packages

[`papilio-sql`](https://github.com/PapilioAPI/papilio-sql) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/SECURITY.md)
