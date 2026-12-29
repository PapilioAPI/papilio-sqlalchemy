<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio SQLAlchemy">
  </picture>
  <h1>Papilio SQLAlchemy</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

مدیریت نشست، تراکنش، مخزن داده، عملیات گروهی و مهاجرت با SQLAlchemy.

نوع ستون متنی را با Mapped تعیین کنید. ثبت خودکار اختیاری است و commit و rollback صریح در دسترس می‌مانند.

## نصب از کد محلی

پایتون >=3.13 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" "papilio-sql @ git+https://github.com/PapilioAPI/papilio-sql.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from enum import Enum
from typing import Literal
from papilio_sqlalchemy.orm import Mapped, Model, col

class Phase(Enum):
    DRAFT = "draft"
    SENT = "sent"

class Message(Model):
    __tablename__ = "messages"
    id: Mapped[int] = col.Int(primary_key=True)
    label: Mapped[Literal["note", "alert"]] = col.Char(16)
    phase: Mapped[Phase] = col.Char(16)
    note: Mapped[str | None] = col.Text(nullable=True)

assert Message(note=None).asrow() == {"note": None}
assert Message().asrow() == {}
```

ستون‌ها در دیتابیس `VARCHAR(16)` هستند. `Literal` فقط برای بررسی ایستای نوع است. مقدار متنی Enum ذخیره می‌شود و هنگام خواندن به عضو همان Enum تبدیل می‌شود. [ثبت تراکنش و رفتار NULL](docs/quickstart.md#session-lifetime).

## امکانات اختیاری

`alembic`, `dishka`, `geo`, `pgvector`

نمونهٔ نصب

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" "papilio-sql @ git+https://github.com/PapilioAPI/papilio-sql.git@main" ".[alembic]"
```

## بسته‌های مرتبط

[`papilio-sql`](https://github.com/PapilioAPI/papilio-sql) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-sqlalchemy/issues)
