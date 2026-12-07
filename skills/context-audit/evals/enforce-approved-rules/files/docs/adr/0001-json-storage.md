# 1. Store expenses in a JSON file

Status: accepted

## Context

tally is a personal tool with a few thousand expenses at most. It should install with no dependencies.

## Decision

Keep all expenses in one JSON file, rewritten atomically on every change.

## Consequences

- No database to install or migrate.
- Every save rewrites the whole file; fine at this size.
- Later: move to SQLite if files grow past about 10 MB.
