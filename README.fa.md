<div align="center" dir="rtl">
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
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

مدیریت نشست، تراکنش، مخزن داده، عملیات گروهی و مهاجرت با SQLAlchemy.

نوع ستون متنی را با Mapped تعیین کنید. ثبت خودکار اختیاری است و commit و rollback صریح در دسترس می‌مانند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-sqlalchemy aiosqlite
```

</div>

## نمونهٔ استفاده

یک سفارش را در SQLite ایجاد کنید، وضعیت پرداخت را تغییر دهید و آن را در همان نشست بخوانید. خروجی 1 True است و خروج موفق تراکنش را ثبت می‌کند.

<div dir="ltr">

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

</div>

ستون‌ها در دیتابیس `VARCHAR(16)` هستند. `Literal` فقط برای بررسی ایستای نوع است. مقدار متنی Enum ذخیره می‌شود و هنگام خواندن به عضو همان Enum تبدیل می‌شود. [ثبت تراکنش و رفتار NULL](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/quickstart.md#session-lifetime).

## امکانات اختیاری

`alembic`, `dishka`, `geo`, `pgvector`

<div dir="ltr">

```sh
python -m pip install "papilio-sqlalchemy[alembic]"
```

</div>

## راهنماهای کاربردی

- [SQLAlchemy migrations](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/migrations.md)
- [SQLite and transaction settings](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/quickstart.md)
- [Async drivers and connection URLs](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/databases.md)
- [Build a feature with SQLAlchemy](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/sqlalchemy.md)

## بسته‌های مرتبط

[`papilio-sql`](https://github.com/PapilioAPI/papilio-sql) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/SECURITY.md)

</div>
