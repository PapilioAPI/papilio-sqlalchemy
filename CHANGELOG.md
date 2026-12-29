# Changelog

## 0.0.2

- Accept `session_options={"autocommit": True}` on the engine and its Dishka provider. The default remains manual. The existing `commit_on_success` option continues to work.
- Leave inactive transactions, explicit transactions and open savepoints to the caller on scope exit.

## 0.0.1

Build typed repositories on asynchronous sessions. Use native SQL expressions, dialect-specific bulk operations, transactions and optional Alembic migrations.
