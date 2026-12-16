---
name: google-flow-video
description: Make short AI videos with Google's video models for Alam. Prefer the Gemini API (Gemini Omni Flash) from code; use the Google Flow web app (flow.google.com) only through Claude in Chrome with Alam watching. Use when he asks for a clip, a product or story video, a b-roll shot, or "make it in Flow".
---

# Google Flow and Gemini Omni Flash video

Sources (checked 16 Dec 2026):
- Video generation overview (Veo 3.1 preview shut down 22 Oct 2026): https://aistudio.google.com/docs/video
- Gemini Omni Flash guide (requests, editing, extension, limits): https://aistudio.google.com/docs/omni
- Pricing page linked from that guide: https://aistudio.google.com/docs/pricing
- Flow web app: https://flow.google.com/ ; Flow credits help page: https://support.google.com/flow/answer/16526234
- Google Terms of Service, "Don't abuse our services": https://policies.google.com/terms

## Pick the route
| Need | Route |
|---|---|
| Repeatable, scripted clips; edit or extend by prompt | A. Gemini API, model `gemini-omni-1.2-flash` |
| Something only the Flow app does (its scene editor, his Flow library, his plan's credits) | B. Flow web app in Claude in Chrome, Alam present |
| Long-form or GA Veo 3.1 | Gemini Enterprise Agent Platform (Google Cloud), not covered here |
Flow has no public API in Google's docs. Do not use unofficial Flow automation tools (e.g. third-party "gflow-cli"); scripting the Flow site can breach Google's terms and put his account at risk.

## Setup (Alam does this himself)
- Route A: a Gemini API key from Google AI Studio (set up billing in AI Studio if his tier needs it for video); `export GEMINI_API_KEY="..."` in `~/.zshrc`. Note the docs use `$API_KEY`; set `API_KEY="$GEMINI_API_KEY"` in the script.
- Route B: be signed in to flow.google.com in his Chrome with Claude in Chrome connected; know his plan's Flow credits.
Claude never creates keys, buys credits, or signs in for him.

## Route A: Gemini API calls (REST, from the Omni guide)
Text to video, file delivered as a URI (use this for anything over 4 MB):
```bash
API_KEY="$GEMINI_API_KEY"
RESP=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-omni-1.2-flash",
    "input": "<scene prompt>",
    "response_format": {"type": "video", "delivery": "uri", "aspect_ratio": "16:9", "resolution": "720p", "duration": "8s"}
  }')
echo "$RESP" > /tmp/omni_resp.json
FILE_ID=$(jq -r '.output_video.uri' /tmp/omni_resp.json | cut -d/ -f2)
INTERACTION_ID=$(jq -r '.id' /tmp/omni_resp.json)
```
Poll, then download:
```bash
while true; do
  STATE=$(curl -s "https://generativelanguage.googleapis.com/v1beta/files/$FILE_ID?key=$API_KEY" | jq -r '.state')
  [ "$STATE" = "ACTIVE" ] && break
  [ "$STATE" = "FAILED" ] && { echo "generation failed"; exit 1; }
  sleep 5
done
curl -L "https://generativelanguage.googleapis.com/v1beta/files/$FILE_ID:download?alt=media&key=$API_KEY" -o clip.mp4
```
Without `delivery: "uri"` the video comes back base64 in `steps[].content[]` where `type` is `video` (REST has no `output_video` shortcut for inline data).

Edit the last result by prompt (no re-upload):
```bash
curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"gemini-omni-1.2-flash","previous_interaction_id":"'"$INTERACTION_ID"'","input":"Make the background a clean white lab."}'
```

Options (from the guide):
- `aspect_ratio`: `16:9` (default) or `9:16`.
- `resolution`: `360p`, `720p` (default), `1080p`, `4k` (the last two are upscaled).
- `duration`: `3s` to `15s`, default `10s`; first/last-frame and extension turns allow 3 to 10 s, extended videos up to 30 s total.
- Up to 6 reference images to keep a character or product consistent.

## Route B: Flow web app with Claude in Chrome
1. Confirm Alam is there and wants credits spent; say roughly how many generations you plan.
2. Open flow.google.com in his signed-in Chrome; Claude writes and pastes prompts, sets options, starts one generation at a time.
3. Ask before each generation that spends credits beyond what he approved; stop at any purchase, plan upgrade, terms box or CAPTCHA and hand that step to him.
4. Download results he approves into the project folder; note the prompt used for each file.
No bulk or unattended runs in Flow.

## Prompt tips (Omni guide)
- One scene, one action; say camera move, lighting, style, and timing ("at 3 s the lid opens").
- Describe the audio you want; there's no negative prompt field, so write "Do not show text on screen" inside the prompt.
- English is the evaluated language.

## Limits and care
- No system instructions, temperature or negative-prompt fields.
- Recognisable real people and (in EEA/UK/Switzerland) minors are blocked in uploads; uploaded-video editing is not available in EEA/UK/Switzerland.
- Every output carries a SynthID watermark.
- Pharma content: no efficacy or safety claims, no real patients, no made-up doctors; label sample videos as illustrative (as done for the BHS stories page).
- Cost: billed per the Gemini API pricing page; check it and tell Alam the estimate before a batch. Never loop retries on a failed generation; each call costs.
