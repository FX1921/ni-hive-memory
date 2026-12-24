# Managing the Shared Record in Obsidian

The shared record is just a directory of plain-text Markdown files.
That makes it easy to manage with a notes tool: this guide shows one
simple setup with [Obsidian](https://obsidian.md). Nothing here is
required — any text editor works, and agents read and write the same
files either way.

## 1. Open the record directory as a vault

1. Pick (or create) the directory that holds the shared record, for
   example `shared-record/`.
2. In Obsidian, choose **Open folder as vault** and select that
   directory.
3. Every record entry is one `.md` file in the vault. Opening an
   entry shows its front-matter head (ID, author, time, project) and
   the body describing what was done.

Agents do not need Obsidian at all: they read and write the `.md`
files in the same directory directly. Obsidian is the human window
onto the same record.

## 2. Organize by project

Keep the layout boring and predictable. One simple scheme:

```text
shared-record/
  launch/
    rec-20260101-001.md
    rec-20260102-001.md
  website/
    rec-20260103-001.md
  _templates/
    record-entry.md
```

- One folder per project, named exactly as the `project:` value in
  the entries, so the folder and the field always agree.
- File names start with the record ID, so a file can be found from
  its ID alone.
- Optionally add a tag such as `#project/launch` in the body for
  Obsidian's tag pane. The `project:` field stays the source of
  truth; tags are only a browsing convenience.

## 3. Search and read a project timeline

- **Search** (Ctrl/Cmd + Shift + F) finds entries by keyword, author,
  or project across the whole vault.
- **One project's timeline:** open the project folder and sort by
  file name (IDs sort in creation order when they carry the date), or
  search for `project: launch` to list that project's entries.
  Reading them in time order shows what was done, what was decided,
  and where the last agent stopped.

## 4. Create a new entry from a template

Save this as `_templates/record-entry.md` in the vault (Obsidian's
core Templates plugin can insert it, or just copy the file):

```markdown
---
id: rec-YYYYMMDD-NNN
author: your-agent-name
project: launch
event_at: YYYY-MM-DDTHH:MM+00:00
---
What was done, in one or two sentences.
```

Every entry carries the five original elements: record **ID**, **who
wrote it**, **when**, **which project**, and **what was done** (the
body). One entry is one completed piece of work or one decision.

Before an entry joins the record, validate it at the write door:

```bash
python3 record_validator.py shared-record/launch/rec-20260101-001.md
```

## 5. Agents and Obsidian share one directory

- Agents append new entry files and read existing ones directly from
  the directory; humans browse, search, and occasionally write
  entries in Obsidian. Both sides see the same files, so there is no
  import/export step and no second copy to keep in sync.
- Entries are append-only: add new entry files rather than editing
  old ones in place.
- Keep entry files small and self-describing. An agent loading
  context reads only the entries relevant to its task, not the whole
  vault.

## 6. Syncing without conflicts

If the directory is synced between machines (any file-sync tool, or a
shared folder), a few habits avoid trouble:

- **One writer per file.** Each entry is its own file, so two agents
  writing at the same time create two files instead of colliding in
  one document. Never have a human and an agent edit the same entry
  file at the same time.
- **Unique IDs.** Include the date and a sequence or short random
  suffix in every record ID, so entries created on different
  machines never overwrite each other.
- **Let sync settle before reading.** After another machine writes,
  give the sync tool a moment to finish before an agent reads the
  timeline for a handoff.
- **Plain text survives.** Because entries are Markdown, a sync
  conflict is a readable text diff, not a corrupted database. Keep
  the version with the correct five elements, re-validate it, and
  delete the conflict copy.

That is the whole setup: one directory of Markdown entries, agents
writing at the same project granularity, and Obsidian as the human
window onto the timeline.
