---
name: setup-backlog
version: 1.0.0
description: |
  Parks an idea or annoyance about the Claude Code setup (hooks, skills, agents, plugins,
  settings, prompts) in a backlog file instead of fixing it mid-task, and lists or triages
  that backlog during the weekly setup session. Use when the user says "anotalo para
  setup", "para el backlog de setup", or asks to review the setup backlog.
trigger: /setup-backlog
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
---

# setup-backlog

Keeps setup work out of client work. Capturing takes one line and returns to the task;
fixing happens in a dedicated session.

## Backlog file

`$SETUP_BACKLOG` if set, otherwise `~/.claude/setup-backlog.md`. Create it with a
`# Setup backlog` heading if missing.

## Usage

- `/setup-backlog <idea>` (or the trigger phrases) — append one line and go back to the
  previous task without further comment:
  `- [ ] YYYY-MM-DD · <repo or "global"> · <idea in one sentence> · <evidence: error text or file, if any>`
  Don't investigate, don't propose a fix, don't open the files involved.
- `/setup-backlog list` — show the open items grouped by area (hooks, skills, agents,
  plugins, settings, other).
- `/setup-backlog triage` — for each open item, propose: fix now, merge with another
  item, or drop, with a one-line reason. Wait for the user's choice; then mark handled
  items `- [x]` and append the date. Never delete lines.
