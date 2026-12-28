# Papilio SQLAlchemy guide

Build typed repositories on asynchronous sessions. Use native SQL expressions, dialect-specific bulk operations, transactions and optional Alembic migrations.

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

## Guides

- [SQLAlchemy migrations](migrations.md)
- [SQLite and transaction settings](quickstart.md)
- [Async drivers and connection URLs](databases.md)
- [Build a feature with SQLAlchemy](sqlalchemy.md)

## Optional dependencies

- `alembic` — `alembic>=1.18.4,<2`
- `dishka` — `dishka>=1.8,<2`
- `geo` — `GeoAlchemy2>=0.20,<0.22`
- `pgvector` — `pgvector>=0.4.2,<0.5`

## Commands

- `papilio-alembic` → `alembic.config:main`
