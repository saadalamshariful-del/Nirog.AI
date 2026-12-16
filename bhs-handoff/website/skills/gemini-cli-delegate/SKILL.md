---
name: gemini-cli-delegate
description: Hand a self-contained task to Google's Gemini CLI from Claude Code (on Alam's Mac) and read the answer back as JSON. Use when Alam asks Claude to "ask Gemini", get a second opinion from Gemini, run Gemini over a big folder or long file, or use a Gemini CLI extension (for example Stitch). Not for cloud sessions without his key.
---

# Gemini CLI: delegate a task and read the result

Sources (checked 16 Dec 2026):
- Install: https://geminicli.com/docs/get-started/installation/
- Auth: https://geminicli.com/docs/get-started/authentication/
- Headless mode: https://geminicli.com/docs/cli/headless/
- Flags: https://geminicli.com/docs/cli/cli-reference/
- Scripting tutorial: https://geminicli.com/docs/cli/tutorials/automation/

## When to use
- A second model's view on a plan, a draft, a diff or a bug.
- Long inputs: run Gemini over a whole folder (`--include-directories`) and get a summary back.
- Gemini CLI extensions Claude can't reach directly (e.g. the Stitch extension, see the stitch skill).
- Do NOT use it to send confidential Beacon/BHS material unless Alam says that file may go to Google.

## Setup (Alam does this himself, once)
1. Node.js 20+ on the Mac.
2. Install one way:
   - `npm install -g @google/gemini-cli`
   - or `brew install gemini-cli`
3. Sign in. Either run `gemini` once and pick Google sign-in, or use a key:
   - Create a Gemini API key in Google AI Studio (https://aistudio.google.com/app/api-keys).
   - `export GEMINI_API_KEY="..."` in `~/.zshrc` (never in a repo or a project file).
   - Start `gemini` once and choose **Use Gemini API key**.
4. Check: `gemini -v` prints a version.
Claude never installs it, creates keys, or signs in for him.

## How Claude calls it
Headless mode starts when you pass `-p/--prompt` or run in a non-TTY. Always ask for JSON.

```bash
gemini -p "<task>" --output-format json > /tmp/gemini_out.json
jq -r '.response' /tmp/gemini_out.json        # the answer
jq '.stats' /tmp/gemini_out.json               # token use and latency
jq '.error // empty' /tmp/gemini_out.json      # error, if any
```

Pipe content in (stdin is prepended to the prompt):
```bash
cat draft.md | gemini -p "Review this for factual errors. List each as: line, problem, fix." --output-format json
```

Reference files inside the prompt with `@path` (shown in Google's tutorial):
```bash
gemini --output-format json -p "Summarize the risks in @docs/plan.md" | jq -r '.response'
```

Useful flags (all from the CLI reference):
| Flag | Use |
|---|---|
| `-m, --model` | `auto` (default), `pro`, `flash`, `flash-lite`, or a full model name |
| `-o, --output-format` | `text`, `json`, `stream-json` |
| `--approval-mode` | `default`, `auto_edit`, `yolo`, `plan` |
| `--include-directories` | add folders to the workspace |
| `-e, --extensions` | limit which extensions load |
| `--allowed-mcp-server-names` | limit MCP servers |
| `-r, --resume` | `latest` or a session index to continue |
| `-s, --sandbox` | run tools in a sandbox |

Streaming progress (JSONL events `init`, `message`, `tool_use`, `tool_result`, `error`, `result`):
```bash
gemini -p "<task>" --output-format stream-json > /tmp/gemini_stream.jsonl
head -1 /tmp/gemini_stream.jsonl   # check the event's key name before filtering with jq
```
(The doc names the event types but not the JSON key that holds them, so look at one line first.)

## Hand-off pattern
1. Write the brief to a file: goal, inputs, output format wanted, limits ("do not edit files").
2. Run read-only first: `--approval-mode plan` for advice, `default` otherwise.
   Use `auto_edit` or `yolo` only when Alam asked for Gemini to change files, and only inside a git repo so `git diff` shows every change.
3. Parse `.response`. Treat it as a colleague's draft, not fact: check claims before passing them on.
4. If Gemini edited files: `git diff --stat` then review the diff yourself before telling Alam it is done.

## Exit codes (headless doc)
`0` success · `1` general or API error · `42` bad prompt or arguments · `53` turn limit exceeded.
On `1`: read `.error`, retry once; if it repeats, stop and report.

## Cost and quota
- Google sign-in uses his account's free or plan quota; an API key bills his AI Studio project per token.
- `.stats` in the JSON shows tokens used: report big runs to Alam.
- Keep prompts tight; don't pipe whole repos when one file will do.

## Limits
- Runs only where it is installed and signed in (his Mac via Claude Code or Remote Control). Cloud sessions here have no key and may block Google hosts.
- Output is model text: verify numbers, citations and code.
- Never pass his key on the command line or write it to a file Claude creates.
