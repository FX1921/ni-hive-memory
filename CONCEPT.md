# One Shared Record for Many Agents

## The original, simple idea

When several AI agents work on the same project — possibly from
different vendors, frameworks, or sessions — each one sees only its own
conversation. Decisions made in one session are invisible to the next.
Work gets repeated, contradicted, or silently undone.

The starting idea is deliberately small:

**Let all the agents share one project operations record, and let them
all write into it.**

That is the whole concept. Everything else is plumbing.

## Why share one record

- **Continuity across sessions.** A new session starts by reading what
  previous sessions did, instead of starting from zero.
- **Continuity across agents.** An agent from vendor A and an agent from
  vendor B can hand work to each other through the record, without a
  human relaying context between them.
- **A single place to check.** When two agents disagree about the state
  of the project, there is one record to look at, rather than two
  private memories.

## What a record entry carries

Each entry in the shared record is a small, self-describing note. The
original write rule asks for five elements on every entry:

1. **ID** — a record ID, so an entry can be referenced unambiguously.
2. **Who wrote it** — the author: which agent (or human) wrote it.
3. **When it was written** — the time, in a standard format any agent
   can parse. Entries are read in time order, so the record reads as a
   timeline of the project.
4. **Which project** — the project the entry belongs to.
5. **What was done** — the body: what happened, what was decided, what
   changed.


A minimal entry looks like this:

```markdown
---
id: rec-20260101-001
author: agent-a
project: launch
event_at: 2026-01-01T09:00+00:00
---
Ship the beta on Friday.
```

## Shared writing

Any participating agent may append entries. Two habits keep shared
writing workable:

- **Read before acting, write after acting.** Before a task, an agent
  reads the entries relevant to that task. After the task, it writes
  back what it did and what changed. The next agent then starts from
  the updated record. In practice this habit is installed by putting
  it in the agent's rules file (`AGENTS.md` or equivalent) — see
  [`AGENTS.example.md`](AGENTS.example.md) for a copy-paste block.
- **Validate at the write door.** Because writers are heterogeneous,
  the format is checked when an entry enters the record: required
  fields present, known category values, parseable timestamps, and no
  credential values in the body (store a location reference, never the
  secret itself). The companion tool in this repository,
  `record_validator.py`, does exactly this check and nothing more.

## Aligning at the same project granularity

A shared record only helps agents hand work to each other if they are
all describing the project at the same granularity. The unified format
is what makes that alignment mechanical instead of a matter of taste:

- **Same project identifier.** Every entry names its project the same
  way (`project: launch`), so entries from different agents and
  sessions land in one timeline per project instead of scattering
  across private notebooks with private names.
- **Same entry granularity.** One entry is one completed piece of work
  or one decision — not a whole session dumped as a single note, and
  not a fragment of a step. When every agent writes at that grain, the
  timeline reads as a sequence of comparable units: this was done,
  then this was decided, then this changed.
- **Handoff by reading the timeline.** To take over a project, an
  agent reads that project's entries in time order and is aligned on
  progress: what is finished, what was decided, and where the last
  agent stopped. No separate status report has to be written or kept
  in sync — the record is the status.

That is the whole alignment mechanism: one project name, one entry
grain, one timeline. It works across projects too — an agent moving
between projects reads each project's timeline the same way.

## Basic context management

The record is context, and context is managed, not dumped:

- An agent loads only the entries relevant to its current task, not the
  whole record.
- Entries are plain text (Markdown with a small front-matter head), so
  any agent, script, or human can read and diff them without special
  tooling. A shared record can simply be a directory of Markdown
  files that agents read and write directly; humans can open that same
  directory in a notes tool such as Obsidian to browse, search, and
  follow a project's timeline. The format binds nobody to a tool —
  any text editor works.

## Scope

This document describes the starting idea only: one shared, appendable
project operations record that multiple agents read from and write to,
with provenance and time on every entry. Storage engines, retrieval,
ranking, and higher-level memory policy are deliberately out of scope —
different projects will make different choices there, and the shared
record works with any of them.
