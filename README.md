# Hermes Antigravity Provider

Adds an **Antigravity CLI** provider to Hermes Desktop so Gemini, Claude, and other `agy` models can appear in the normal Hermes model picker.

This is a small compatibility patch, not a fork of Hermes Agent.

## What It Adds

- Provider id: `antigravity`
- Aliases: `agy`, `antigravity-cli`
- Runtime route: `agy --prompt ... --model ...`
- Hermes base URL marker: `acp://antigravity`
- Model picker entries:
  - `Gemini 3.1 Pro (High)`
  - `Gemini 3.1 Pro (Low)`
  - `Gemini 3.5 Flash (High)`
  - `Gemini 3.5 Flash (Medium)`
  - `Gemini 3.5 Flash (Low)`
  - `Claude Opus 4.6 (Thinking)`
  - `Claude Sonnet 4.6 (Thinking)`
  - `GPT-OSS 120B (Medium)`

## Requirements

- Hermes Agent / Hermes Desktop installed locally.
- Antigravity CLI installed and logged in.
- `agy` available on `PATH`, or one of:
  - `HERMES_ANTIGRAVITY_COMMAND=/absolute/path/to/agy`
  - `AGY_CLI_PATH=/absolute/path/to/agy`

This was tested against a local Hermes Desktop 0.17.x tree.

## Install

```bash
python3 install.py
```

If your Hermes Agent checkout is not at `~/.hermes/hermes-agent`:

```bash
python3 install.py --hermes-root /path/to/hermes-agent
```

The installer creates timestamped `.bak-...` files before editing.

## Verify

```bash
agy --prompt 'Return exactly: AGY_OK' --model 'Gemini 3.5 Flash (Low)' --print-timeout 60s
python3 -m py_compile ~/.hermes/hermes-agent/agent/antigravity_cli_client.py
```

Then restart Hermes Desktop and open the model picker. `Antigravity CLI` should show as an authenticated provider when `agy` is available.

## Environment

- `HERMES_ANTIGRAVITY_COMMAND`: explicit `agy` executable path or command.
- `AGY_CLI_PATH`: fallback explicit `agy` path.
- `HERMES_ANTIGRAVITY_ARGS`: extra args appended to every `agy` call.
- `ANTIGRAVITY_BASE_URL`: optional override, defaults to `acp://antigravity`.

## Notes

Hermes calls the provider through a minimal OpenAI-compatible facade. Tool-call text extraction is reused from Hermes' Copilot ACP adapter.

The Antigravity CLI owns the real provider auth, account, quota, and model availability. If `agy` cannot run, Hermes will show the provider as unavailable.

