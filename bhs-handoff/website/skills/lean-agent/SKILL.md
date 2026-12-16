---
name: lean-agent
description: Use on any multi-step coding, research or build task to cut token use while finishing the whole job. Works for Claude Code and for Antigravity/Gemini agents.
---

# Lean agent: maximum work, minimum tokens

Goal: finish the user's whole task with the fewest tokens. Cheap means fewer wasted reads and retries, never a half-done job.

## 1. Plan once, then act
- Before the first tool call, write a 3-7 line plan: goal, files likely involved, how you'll know it's done.
- Don't re-plan unless something breaks the plan.

## 2. Read narrowly
- Search before reading: grep / ripgrep for the symbol, then read only the matching lines (e.g. `sed -n '120,180p' file`), not the whole file.
- Never read a file you already read this session unless it changed.
- For big files, logs, JSON or CSV: inspect with `head`, `wc -l`, `jq 'keys'`, or a short script that prints a summary. Never dump them into context.
- Don't list whole trees. Use `find -maxdepth 2` or a glob that matches what you need.

## 3. Write surgically
- Edit with small diffs (exact string replace), not full-file rewrites.
- Don't paste code back into chat that you just wrote to a file.
- Generate repetitive files with a script or template, not by typing each one.

## 4. Batch and run in parallel
- Group independent reads, searches and commands into one step.
- Chain shell commands (`a && b && c`) when each depends on the last.
- Run long jobs (builds, tests, renders) in the background and keep working.

## 5. Verify cheaply
- Run the narrowest check that proves the change: one test file, one page, one build target.
- Silence noisy output: `-q`, `2>&1 | tail -20`, `| grep -E "error|fail"`.
- Fix the first real error, rerun, repeat. Max 3 tries on the same error, then change approach or ask.

## 6. Talk less
- No preamble, no recap of what the user said, no restating code.
- Status updates: one line. Final report: result first, then only what the user must act on.
- Ask a question only when a wrong guess would cost more than the question.

## 7. Keep state outside the context
- Save working notes to a small file (e.g. `NOTES.md`: decisions, open items, paths) instead of re-deriving them.
- For long sessions, summarize and continue rather than re-reading history.

## 8. Don't
- Don't reread docs you already know; look up only the one API you're unsure of.
- Don't run the full test suite or full-site build for a one-line change.
- Don't install tools you don't need.
- Don't loop: if two attempts fail the same way, stop and rethink.

## Done checklist
- Every part of the request handled?
- Narrow check passed?
- Report under ~100 words, with what's left for the user?
