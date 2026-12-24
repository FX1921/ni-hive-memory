# Shared project record — rules for your AGENTS.md

Copy the block below into your agent's `AGENTS.md` (or the equivalent
rules file your agent reads at startup), adjust the record location and
your author name, and every participating agent follows the same two
habits: read before acting, write after acting.

```markdown
## Shared project record

We keep one shared project operations record that all agents read from
and write to. It lives at <RECORD_LOCATION> (a folder of Markdown
entries, a shared store, or wherever your project keeps it).

- Before starting a task, read the entries relevant to that task and
  project. Load only what is relevant, not the whole record. Do not
  redo work the record shows as done, and do not ask the user for
  information the record already carries.
- After finishing a task, write back what you did and what changed,
  without being asked. One entry is one completed piece of work or one
  decision.
- Every entry carries the five elements: `id` (record ID), `author`
  (who wrote it — use your agent name, e.g. `agent-a`), `event_at`
  (when, ISO 8601), `project` (which project, named the same way by
  every agent), and the body (what was done).
- Validate each entry at the write door before it enters the record:

      python3 record_validator.py <entry-file>

  Fix every error it reports; never write an entry that fails
  validation.
- Never write a credential value into an entry. Store a location
  reference instead, never the secret itself.
```

That is the whole integration: one rules block per agent, one shared
record, one format check at the write door. Storage, retrieval, and
ranking stay whatever your project already uses — see
[`CONCEPT.md`](CONCEPT.md) for the idea behind it.
