---
name: stitch-design
description: Let Claude create and edit UI designs in Google Stitch through Stitch's official remote MCP server, then pull the screens back to build code. Use when Alam asks for screens, page mockups, design variants or a design system from Stitch, or wants a Stitch design turned into a page for the BHS or pharma sites.
---

# Google Stitch via MCP

Sources (checked 16 Dec 2026):
- MCP setup, auth and tool list: https://stitch.google.com/docs/mcp/setup
- Full tool schemas: https://stitch.google.com/docs/mcp/reference
- Design-to-code codelab (Antigravity + Stitch MCP): https://codelabs.developers.google.com/design-to-code-with-antigravity-stitch
- Terms: Stitch MCP use falls under the Google APIs Terms of Service (linked at the bottom of the setup page).

## When to use
- New screens from a text brief (landing page, portal page, mobile screen).
- Variants of an existing screen, or edits by instruction.
- A shared design system (colours, type, tokens) applied across screens.
Then Claude (or Antigravity) builds the real HTML/CSS from the screen, and Claude checks it.

## Setup (Alam does this himself)
Route A, API key (simplest, for Claude Code on his Mac):
1. In Stitch's Settings page (linked from the setup doc) > API Keys > Create API Key. Store it in a password manager.
2. Add the server to Claude Code at user scope:
   ```bash
   claude mcp add stitch --transport http https://stitch.googleapis.com/mcp \
     --header "X-Goog-Api-Key: <his key>" -s user
   ```
3. Restart Claude Code; the `stitch` tools appear.

Route B, through Gemini CLI (if he prefers Gemini to hold the key):
`gemini extensions install https://github.com/gemini-cli-extensions/stitch` then Claude drives it with the gemini-cli skill.

Route C, inside Antigravity: Agent Panel > three dots > MCP Servers > Manage MCP Servers > View raw config, add
`{"mcpServers":{"stitch":{"serverUrl":"https://stitch.googleapis.com/mcp","headers":{"X-Goog-Api-Key":"<key>"}}}}`.

OAuth instead of a key needs a Google Cloud project, `gcloud auth application-default login`, enabling `stitch.googleapis.com`, and an access token that expires about every hour (steps on the setup page). Use it only if he can't store a key.

Claude never creates the key, signs in, or edits his MCP config for him.

## Tools the server gives (from the setup page)
| Tool | Main inputs |
|---|---|
| `create_project` | `title` |
| `list_projects` | `filter` (owned or shared) |
| `get_project` | `name` |
| `list_screens` | `projectId` |
| `get_screen` | `name` |
| `generate_screen_from_text` | `projectId`, `prompt`, `modelId` (`GEMINI_3_FLASH` or `GEMINI_3_1_PRO`) |
| `edit_screens` | `projectId`, `selectedScreenIds[]`, `prompt` |
| `generate_variants` | `projectId`, `selectedScreenIds[]`, `prompt`, `variantOptions` |
| `create_design_system` | `designSystem`, optional `projectId` |
| `update_design_system` | `name`, `projectId`, `designSystem` |
| `list_design_systems` | optional `projectId` |
| `apply_design_system` | `projectId`, `selectedScreenInstances` (from `get_project`), `assetId` |
Read the reference page for exact schemas before the first call in a session; names above may gain fields.

## Workflow
1. `list_projects`; reuse a project if Alam named one, else `create_project` with a clear title (e.g. "BHS partner portal").
2. Optional: `create_design_system` with BHS brand colours and type, so every screen matches.
3. `generate_screen_from_text` with a tight brief: audience, page purpose, sections in order, brand colours, desktop or mobile. Use `GEMINI_3_FLASH` for drafts, `GEMINI_3_1_PRO` for the final pass.
4. `list_screens` then `get_screen` to read what was made; show Alam the screen (link or image the tool returns).
5. Iterate with `edit_screens` ("make the hero shorter, move the CTA up") or `generate_variants` (2 to 3 options), not new projects.
6. `apply_design_system` when the look is agreed.
7. Build: take the fields `get_screen` returns (check the reference for code or image fields) and write the page into the site repo. Claude reviews the code; nothing is published by this skill.

## Prompting tips
- One screen per call; name the screen in the prompt so `list_screens` stays readable.
- Give real copy where it exists (product names, claims Alam approved); never invent medical claims or certificates.
- State the device and width ("desktop, 1440 px").

## Cost and limits
- Generation uses his Stitch account's allowance; there is no price on the setup page, so check the Stitch site if he asks.
- The API key gives full access to his designs: keep it out of repos, chats and files Claude writes.
- Remote server: if calls fail with "Unauthenticated", the key was revoked or (OAuth) the token expired. Tell Alam; don't loop.
- Unofficial tools (e.g. the third-party `stitch-mcp` CLI on GitHub) are not needed; prefer the official server.
