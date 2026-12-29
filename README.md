<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio SQLAlchemy">
  </picture>
  <h1>Papilio SQLAlchemy</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Build typed repositories on asynchronous sessions. Use native SQL expressions, dialect-specific bulk operations, transactions and optional Alembic migrations.

Use Mapped annotations to type character columns. Configure commit_on_success per session factory or call commit and rollback explicitly.

## Install from a checkout

Python >=3.13 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" "papilio-sql @ git+https://github.com/PapilioAPI/papilio-sql.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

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

Both columns use `VARCHAR(16)`. Literal narrows the static type. The enum stores its string value and reads back as a member. [Session lifetime and SQL NULL](docs/quickstart.md#session-lifetime).

## Optional features

`alembic`, `dishka`, `geo`, `pgvector`

Example installation

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" "papilio-sql @ git+https://github.com/PapilioAPI/papilio-sql.git@main" ".[alembic]"
```

## Related packages

[`papilio-sql`](https://github.com/PapilioAPI/papilio-sql) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-sqlalchemy/issues)
