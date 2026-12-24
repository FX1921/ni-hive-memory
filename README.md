# Agent Memory Record Validator

A tiny, dependency-free validator for the front-matter head of a memory
record — the kind of record multiple agents write when they share memory
and write into a common store, whatever vendor or framework each agent
comes from.

When several agents share memory, the first thing that breaks is the
record format: one agent omits where a fact came from, another invents a
category name, a third writes a timestamp nobody can parse. This tool is
the boring guardrail at the write door. It checks only the head of a
record:

- the five original write-rule elements are present: record **ID**
  (`id`), **who wrote it** (`author`), **when it was written**
  (`event_at`), **which project** (`project`), and **what was done**
  (the non-empty body)
- enumerated fields use known values
- timestamp fields parse as ISO 8601
- the body contains no obvious credential value (store a location
  reference, never the secret itself)

That is all it does. It is a standalone piece of basic context-management
plumbing: it does not store, index, rank, retrieve, or interpret records,
and it makes no decision about what deserves to be remembered. Shared
storage, write coordination, and retrieval are your system's job; this
validator just makes sure every record that enters carries its provenance
in a shape other agents can read. Because every entry names its project
the same way and covers one completed piece of work or one decision,
agents hand projects to each other at the same granularity: read the
project timeline in time order and progress is aligned. See
[`CONCEPT.md`](CONCEPT.md) for the original shared-record idea.

## Record format

Records are Markdown text with a `---` front-matter head:

```markdown
---
id: rec-20260101-001
author: agent-a
project: launch
event_at: 2026-01-01T09:00+00:00
---
Ship the beta on Friday.
```

See [`examples/`](examples/) for synthetic sample records.

## Install

No dependencies — Python 3.9+ standard library only.

```bash
git clone https://github.com/FX1921/agent-memory-record-validator.git
cd agent-memory-record-validator
python3 record_validator.py --selftest
```

Or copy the single file `record_validator.py` into your own project.

## Let your agent install it

You do not have to wire this up by hand. Send your agent this prompt
and let it pull the project, install it, write its own rules, and plan
its read/write scheduling from there:

```text
Set up the shared project record from
https://github.com/FX1921/agent-memory-record-validator :

1. Clone the repository and run `python3 record_validator.py
   --selftest` to confirm the validator works.
2. Read CONCEPT.md and AGENTS.example.md.
3. Create the shared record directory (one folder per project, plus
   `_templates/record-entry.md` from OBSIDIAN.md), and write the first
   entry recording this setup. If Obsidian is not installed and the
   user wants it, download and install it from obsidian.md and open
   the record directory as a vault.
4. Copy the rules block from AGENTS.example.md into your own
   AGENTS.md (or your equivalent startup rules file). Fill in the
   placeholders: where our shared record lives, and your author
   name. Show me the filled-in block before you rely on it.
5. From then on, plan your work around the record: before a task,
   read the timeline entries for that project; after a task, write
   back one entry per completed piece of work or decision, carrying
   id, author, event_at, project, and what was done, and validate
   it with record_validator.py before it enters the record.
6. When another agent hands a project to you (or you hand one over),
   align by reading that project's entries in time order — same
   project name, same entry granularity — instead of asking for a
   separate status report.
```

Once installed, the agent schedules itself around the record:

- **Before a task** it reads only the entries relevant to that
  project, in time order, so it starts aligned with what other
  agents already did and decided.
- **After a task** it writes back what it did and what changed,
  without being asked, one entry per completed piece of work or
  decision, validated at the write door.
- **Across agents and projects** the same project name and the same
  entry granularity keep handovers aligned: whoever picks a project
  up reads its timeline and knows where the last agent stopped.

## Usage

### 1. Give your agent the read/write rules

The shared record only works if every agent actually reads it before
acting and writes back after acting. That behaviour comes from the
agent's rules file: copy the block in
[`AGENTS.example.md`](AGENTS.example.md) into your agent's `AGENTS.md`
(or the equivalent startup rules file), adjust the record location and
author name, and the agent will:

- read the entries relevant to a task before starting it,
- write back what it did and what changed after finishing, as entries
  carrying the five elements (ID, author, time, project, what was
  done),
- run this validator on each entry before it enters the record.

### 2. Validate entries at the write door

Command line:

```bash
python3 record_validator.py examples/valid-decision.md
python3 record_validator.py --selftest
```

As a library:

```python
from record_validator import validate_text, parse_head

errors = validate_text(open("record.md", encoding="utf-8").read())
if errors:
    print("rejected:", errors)
```

## Recommended: browse the record in Obsidian

Entries are plain-text Markdown files, so the shared record can simply
be a directory of `.md` files that agents read and write directly. For
humans, [Obsidian](https://obsidian.md) is a convenient way to manage
that directory: open the shared record folder as a vault and you can
browse entries, search across them, and follow one project's timeline
by its `project:` field, while agents keep reading and writing the
same files underneath. Nothing is locked in — the record stays plain
Markdown, so any text editor, script, or other notes tool works just
as well. See [`OBSIDIAN.md`](OBSIDIAN.md) for a step-by-step setup:
vault layout by project, search and timeline reading, an entry
template, and sync habits that avoid edit conflicts.

## Tests

```bash
python3 -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE).
