---
name: antigravity-delegate
description: Hand a coding or multi-step agent task to Google Antigravity through its CLI (`agy`) in headless mode, then read the structured result and check its work. Use when Alam asks Claude to "give this to Antigravity", run an Antigravity agent or subagent, or get a Gemini-powered agent to build or fix something in a repo on his Mac.
---

# Antigravity CLI: delegate an agent task

Sources (checked 16 Dec 2026):
- Headless mode and flags: https://antigravity.google/docs/cli/headless/
- Sign-in and API key: https://antigravity.google/docs/install/
- Download page (install script): https://antigravity.google/download/
- Product overview (App, CLI, IDE, SDK): https://antigravity.google/docs/overview/
- Design-to-code codelab (Antigravity + Stitch): https://codelabs.developers.google.com/design-to-code-with-antigravity-stitch

## When to use
- A bounded build or fix task Alam wants Antigravity's agent to do (e.g. "scaffold the BHS contact form", "write tests for build.py").
- Parallel work: Claude plans and reviews, Antigravity implements one piece.
- Turning Stitch designs into code (Antigravity can hold the Stitch MCP server, see the stitch skill).
Not for: anything that sends mail, deploys, or touches production. Not for confidential partner data unless Alam says it may go to Google.

## Setup (Alam does this himself)
1. Install the CLI (macOS/Linux, from the download page):
   `curl -fsSL https://antigravity.google/cli/install.sh | bash`
   Read the script first if unsure; `--skip-path` and `--skip-aliases` stop it editing shell profiles.
2. Sign in once interactively: `agy login` (opens a browser). Headless runs reuse these cached credentials.
   Check any time: `agy login --status` (exit 0 = signed in).
3. Optional, pay per token instead of plan quota: create a Gemini API key in AI Studio, then
   - put `{"modelProvider": "gemini"}` in `~/.gemini/antigravity-cli/settings.json`
   - `export GEMINI_API_KEY="..."` in `~/.zshrc` (the CLI reads only this variable, not `.env` files).
4. Run `agy models` and `agy agents` once to see what his plan offers.
Claude never installs, signs in, or creates keys for him.

## How Claude calls it
Response goes to stdout, diagnostics to stderr. Always use JSON and a timeout.

```bash
cd /path/to/repo
agy -p "$(cat /tmp/agy_brief.md)" \
  --output-format json \
  --print-timeout 20m > /tmp/agy_out.json

jq -r '.status' /tmp/agy_out.json          # SUCCESS | ERROR | CANCELED | INTERRUPTED | INVALID | WAITING | RUNNING
jq -r '.response' /tmp/agy_out.json        # the agent's answer
jq -r '.error // empty' /tmp/agy_out.json
jq '.usage' /tmp/agy_out.json              # input/output/thinking/total tokens
jq -r '.conversation_id' /tmp/agy_out.json # keep this to continue
```

Structured result with a schema (parsed object lands in `.structured_output`):
```bash
agy -p "List the files you changed and why." --output-format json \
  --json-schema '{"type":"object","properties":{"files":{"type":"array","items":{"type":"object","properties":{"path":{"type":"string"},"why":{"type":"string"}},"required":["path","why"]}}},"required":["files"]}' \
  | jq '.structured_output'
```

Follow-up turns:
```bash
agy -p "Now add tests for that." --conversation "$CONV_ID" --output-format json
agy -p "Continue." --continue --output-format json      # most recent conversation
```

Watch progress and tool calls (NDJSON: `init`, `step_update`, `result`):
```bash
agy -p "<task>" --output-format stream-json \
  | jq -c 'select(.event=="step_update" and .step_update.step_type=="tool") | .step_update.tool_info | {name, parameters}'
```

Flag reference (all from the headless doc): `-p/--print/--prompt`, `--output-format text|json|stream-json`, `--input-format text|stream-json`, `--json-schema`, `--model` (see `agy models`), `--effort low|medium|high|xhigh|max`, `--agent` (see `agy agents`), `-c/--continue`, `--conversation <id>`, `--dangerously-skip-permissions`, `--print-timeout`, `--sandbox`.

## Permissions (important)
- Default `permission_mode` is `request-review`: headless runs that need approval can end with status `WAITING`.
- `--dangerously-skip-permissions` auto-approves every tool call, including shell commands. Use it only when Alam has asked for that run, only inside a git repo with a clean tree, preferably with `--sandbox`. Tell him before using it.
- Better: give a narrow brief and let the run stop at `WAITING`, then report what it wants to do.

## Hand-off pattern
1. Brief file: goal, repo path, files it may touch, files it must not touch, how to test, "do not commit or push".
2. `git status` must be clean before the run, so every change is visible after.
3. Run with `--output-format json --print-timeout`.
4. If `status != SUCCESS`: read `.error`, retry once at most; stop after that and report.
5. Review: `git diff --stat`, read the diff, run the tests yourself. Claude owns the final quality.
6. Report to Alam: what Antigravity changed, what you checked, tokens used from `.usage`.

## Cost and quota
- Signed-in runs use his Antigravity plan (Free, Pro, Ultra, or a business plan).
- API-key runs bill his Google AI Studio project per token.
- `.usage.total_tokens` per run; mention large runs.

## Limits
- Only works where `agy` is installed and signed in (his Mac). A cloud session here has no credentials.
- Not authenticated in a non-TTY = exits with `authentication required`; tell Alam to run `agy login`.
- Agent output is unverified until you review the diff and run tests.
