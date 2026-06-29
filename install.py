#!/usr/bin/env python3
"""Install Antigravity CLI provider support into a local Hermes Agent tree."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path


ANTIGRAVITY_CLIENT = '''"""OpenAI-client-compatible facade for Antigravity CLI one-shot calls.

Hermes can list and select Antigravity models in the normal model picker, then
each model turn is delegated to `agy --prompt`. The CLI owns auth, quota, and
provider routing.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from types import SimpleNamespace
from typing import Any

from agent.copilot_acp_client import (
    _completion_to_stream_chunks,
    _extract_tool_calls_from_text,
    _format_messages_as_prompt,
)

ANTIGRAVITY_MARKER_BASE_URL = "acp://antigravity"
_DEFAULT_TIMEOUT_SECONDS = 300.0


def _resolve_command() -> str:
    return (
        os.getenv("HERMES_ANTIGRAVITY_COMMAND", "").strip()
        or os.getenv("AGY_CLI_PATH", "").strip()
        or shutil.which("agy")
        or "agy"
    )


def _resolve_extra_args() -> list[str]:
    raw = os.getenv("HERMES_ANTIGRAVITY_ARGS", "").strip()
    if not raw:
        return []
    import shlex

    return shlex.split(raw)


def _strip_reasoning_blocks(text: str) -> tuple[str, str]:
    reasoning_parts: list[str] = []

    def repl(match: re.Match[str]) -> str:
        reasoning_parts.append(match.group(1).strip())
        return ""

    cleaned = re.sub(r"<think>\\s*(.*?)\\s*</think>", repl, text, flags=re.DOTALL | re.IGNORECASE)
    return cleaned.strip(), "\\n\\n".join(p for p in reasoning_parts if p)


class _AntigravityCompletions:
    def __init__(self, client: "AntigravityCLIClient"):
        self._client = client

    def create(self, **kwargs: Any) -> Any:
        return self._client._create_chat_completion(**kwargs)


class _AntigravityChat:
    def __init__(self, client: "AntigravityCLIClient"):
        self.completions = _AntigravityCompletions(client)


class AntigravityCLIClient:
    """Minimal chat.completions facade backed by `agy --prompt`."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        command: str | None = None,
        args: list[str] | None = None,
        timeout: float | None = None,
        **_: Any,
    ):
        self.api_key = api_key or "antigravity"
        self.base_url = base_url or ANTIGRAVITY_MARKER_BASE_URL
        self._command = command or _resolve_command()
        self._args = list(args or _resolve_extra_args())
        self._timeout = float(timeout) if isinstance(timeout, (int, float)) else _DEFAULT_TIMEOUT_SECONDS
        self.chat = _AntigravityChat(self)
        self.is_closed = False

    def close(self) -> None:
        self.is_closed = True

    def _create_chat_completion(
        self,
        *,
        model: str | None = None,
        messages: list[dict[str, Any]] | None = None,
        timeout: float | None = None,
        tools: list[dict[str, Any]] | None = None,
        tool_choice: Any = None,
        stream: bool = False,
        **_: Any,
    ) -> Any:
        prompt_text = _format_messages_as_prompt(
            messages or [],
            model=model,
            tools=tools,
            tool_choice=tool_choice,
        )
        effective_timeout = float(timeout) if isinstance(timeout, (int, float)) else self._timeout
        raw_text = self._run_prompt(prompt_text, model=model or "", timeout_seconds=effective_timeout)
        cleaned_text, reasoning_text = _strip_reasoning_blocks(raw_text)
        tool_calls, final_text = _extract_tool_calls_from_text(cleaned_text)

        usage = SimpleNamespace(
            prompt_tokens=0,
            completion_tokens=0,
            total_tokens=0,
            prompt_tokens_details=SimpleNamespace(cached_tokens=0),
        )
        assistant_message = SimpleNamespace(
            content=final_text,
            tool_calls=tool_calls,
            reasoning=reasoning_text or None,
            reasoning_content=reasoning_text or None,
            reasoning_details=None,
        )
        completion = SimpleNamespace(
            choices=[SimpleNamespace(message=assistant_message, finish_reason="tool_calls" if tool_calls else "stop")],
            usage=usage,
            model=model or "antigravity",
        )
        if stream:
            return _completion_to_stream_chunks(completion)
        return completion

    def _run_prompt(self, prompt_text: str, *, model: str, timeout_seconds: float) -> str:
        cmd = [self._command, "--prompt", prompt_text, "--print-timeout", f"{int(timeout_seconds)}s"]
        if model:
            cmd += ["--model", model]
        cmd += self._args

        try:
            proc = subprocess.run(
                cmd,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=timeout_seconds + 10,
                cwd=os.getcwd(),
            )
        except FileNotFoundError as exc:
            raise RuntimeError(
                "Could not find Antigravity CLI `agy`. Install it or set HERMES_ANTIGRAVITY_COMMAND."
            ) from exc
        if proc.returncode != 0:
            stderr = (proc.stderr or "").strip()
            raise RuntimeError(f"Antigravity CLI failed ({proc.returncode}): {stderr[:2000]}")
        return (proc.stdout or "").strip()
'''


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def backup(path: Path) -> Path:
    stamp = time.strftime("%Y%m%d-%H%M%S")
    dest = path.with_name(f"{path.name}.bak-{stamp}")
    shutil.copy2(path, dest)
    return dest


def replace_once(text: str, old: str, new: str, label: str) -> tuple[str, bool]:
    if new in text:
        return text, False
    if old not in text:
        idempotent_markers = {
            "agent runtime client branch": 'agent.provider == "antigravity"',
            "runtime provider condition": 'provider in {"copilot-acp", "antigravity"}',
            "runtime provider id": '"provider": provider',
            "provider overlay": '"antigravity": HermesOverlay',
            "model list": '"antigravity": [',
            "canonical provider": 'ProviderEntry("antigravity"',
            "provider aliases": '"agy": "antigravity"',
            "external process auth status": 'overlay.auth_type == "external_process"',
            "model discovery provider set": '"antigravity"}',
            "antigravity base url constant": "DEFAULT_ANTIGRAVITY_BASE_URL",
            "auth provider registry": '"antigravity": ProviderConfig',
            "auth provider aliases": '"agy": "antigravity"',
            "auth status dispatcher": 'target in {"copilot-acp", "antigravity"}',
            "antigravity missing-command error": "missing_antigravity_cli",
            "external process placeholder api key": 'if provider_id == "antigravity" else "copilot-acp"',
        }
        marker = idempotent_markers.get(label)
        if marker and marker in text:
            return text, False
        raise RuntimeError(f"Could not find patch anchor: {label}")
    return text.replace(old, new, 1), True


def patch_file(path: Path, edits: list[tuple[str, str, str]]) -> bool:
    text = read(path)
    original = text
    for old, new, label in edits:
        text, _changed = replace_once(text, old, new, label)
    if text == original:
        return False
    backup(path)
    write(path, text)
    return True


def patch_auth_external_process(path: Path) -> bool:
    text = read(path)
    original = text
    old_command_block = '''    command = (
        os.getenv("HERMES_COPILOT_ACP_COMMAND", "").strip()
        or os.getenv("COPILOT_CLI_PATH", "").strip()
        or "copilot"
    )
    raw_args = os.getenv("HERMES_COPILOT_ACP_ARGS", "").strip()
    args = shlex.split(raw_args) if raw_args else ["--acp", "--stdio"]
'''
    new_command_block = '''    if provider_id == "antigravity":
        command = (
            os.getenv("HERMES_ANTIGRAVITY_COMMAND", "").strip()
            or os.getenv("AGY_CLI_PATH", "").strip()
            or "agy"
        )
        raw_args = os.getenv("HERMES_ANTIGRAVITY_ARGS", "").strip()
        args = shlex.split(raw_args) if raw_args else []
    else:
        command = (
            os.getenv("HERMES_COPILOT_ACP_COMMAND", "").strip()
            or os.getenv("COPILOT_CLI_PATH", "").strip()
            or "copilot"
        )
        raw_args = os.getenv("HERMES_COPILOT_ACP_ARGS", "").strip()
        args = shlex.split(raw_args) if raw_args else ["--acp", "--stdio"]
'''
    while text.count('if provider_id == "antigravity":') < 2 and old_command_block in text:
        text = text.replace(old_command_block, new_command_block, 1)

    old_error_block = '''    if not resolved_command and not base_url.startswith("acp+tcp://"):
        raise AuthError(
            f"Could not find the Copilot CLI command '{command}'. "
            "Install GitHub Copilot CLI or set HERMES_COPILOT_ACP_COMMAND/COPILOT_CLI_PATH.",
            provider=provider_id,
            code="missing_copilot_cli",
        )
'''
    new_error_block = '''    if not resolved_command and not base_url.startswith("acp+tcp://"):
        if provider_id == "antigravity":
            raise AuthError(
                f"Could not find the Antigravity CLI command '{command}'. "
                "Install Antigravity CLI or set HERMES_ANTIGRAVITY_COMMAND/AGY_CLI_PATH.",
                provider=provider_id,
                code="missing_antigravity_cli",
            )
        raise AuthError(
            f"Could not find the Copilot CLI command '{command}'. "
            "Install GitHub Copilot CLI or set HERMES_COPILOT_ACP_COMMAND/COPILOT_CLI_PATH.",
            provider=provider_id,
            code="missing_copilot_cli",
        )
'''
    if new_error_block not in text:
        text, _ = replace_once(text, old_error_block, new_error_block, "antigravity missing-command error")

    text, _ = replace_once(
        text,
        '        "api_key": "copilot-acp",\n',
        '        "api_key": "antigravity" if provider_id == "antigravity" else "copilot-acp",\n',
        "external process placeholder api key",
    )

    if text == original:
        return False
    backup(path)
    write(path, text)
    return True


def install(root: Path, skip_smoke: bool = False) -> None:
    root = root.expanduser().resolve()
    if not (root / "agent").is_dir() or not (root / "hermes_cli").is_dir():
        raise SystemExit(f"Not a Hermes Agent tree: {root}")

    if not skip_smoke:
        command = os.getenv("HERMES_ANTIGRAVITY_COMMAND") or os.getenv("AGY_CLI_PATH") or shutil.which("agy")
        if not command:
            raise SystemExit("Could not find `agy`. Set HERMES_ANTIGRAVITY_COMMAND or AGY_CLI_PATH.")
        proc = subprocess.run(
            [command, "--prompt", "Return exactly: AGY_OK", "--print-timeout", "60s"],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=75,
        )
        if proc.returncode != 0:
            raise SystemExit(f"`agy` smoke failed: {proc.stderr.strip()[:1000]}")

    client_path = root / "agent" / "antigravity_cli_client.py"
    if client_path.exists() and read(client_path) != ANTIGRAVITY_CLIENT:
        backup(client_path)
    write(client_path, ANTIGRAVITY_CLIENT)

    patch_file(
        root / "agent" / "agent_runtime_helpers.py",
        [(
            '    _validate_base_url(client_kwargs.get("base_url"))\\n'
            '    if agent.provider == "copilot-acp" or str(client_kwargs.get("base_url", "")).startswith("acp://copilot"):\\n',
            '    _validate_base_url(client_kwargs.get("base_url"))\\n'
            '    if agent.provider == "antigravity" or str(client_kwargs.get("base_url", "")).startswith("acp://antigravity"):\\n'
            '        from agent.antigravity_cli_client import AntigravityCLIClient\\n\\n'
            '        client = AntigravityCLIClient(**client_kwargs)\\n'
            '        _ra().logger.info(\\n'
            '            "Antigravity CLI client created (%s, shared=%s) %s",\\n'
            '            reason,\\n'
            '            shared,\\n'
            '            agent._client_log_context(),\\n'
            '        )\\n'
            '        return client\\n'
            '    if agent.provider == "copilot-acp" or str(client_kwargs.get("base_url", "")).startswith("acp://copilot"):\\n',
            "agent runtime client branch",
        )],
    )

    patch_file(
        root / "hermes_cli" / "runtime_provider.py",
        [
            ('    if provider == "copilot-acp":\\n', '    if provider in {"copilot-acp", "antigravity"}:\\n', "runtime provider condition"),
            ('            "provider": "copilot-acp",\\n', '            "provider": provider,\\n', "runtime provider id"),
        ],
    )

    patch_file(
        root / "hermes_cli" / "providers.py",
        [(
            '    "copilot-acp": HermesOverlay(\\n'
            '        transport="codex_responses",\\n'
            '        auth_type="external_process",\\n'
            '        base_url_override="acp://copilot",\\n'
            '        base_url_env_var="COPILOT_ACP_BASE_URL",\\n'
            '    ),\\n',
            '    "copilot-acp": HermesOverlay(\\n'
            '        transport="codex_responses",\\n'
            '        auth_type="external_process",\\n'
            '        base_url_override="acp://copilot",\\n'
            '        base_url_env_var="COPILOT_ACP_BASE_URL",\\n'
            '    ),\\n'
            '    "antigravity": HermesOverlay(\\n'
            '        transport="openai_chat",\\n'
            '        auth_type="external_process",\\n'
            '        base_url_override="acp://antigravity",\\n'
            '        base_url_env_var="ANTIGRAVITY_BASE_URL",\\n'
            '    ),\\n',
            "provider overlay",
        )],
    )

    patch_file(
        root / "hermes_cli" / "models.py",
        [
            (
                '    "copilot-acp": [\\n        "copilot-acp",\\n    ],\\n',
                '    "copilot-acp": [\\n        "copilot-acp",\\n    ],\\n'
                '    "antigravity": [\\n'
                '        "Gemini 3.1 Pro (High)",\\n'
                '        "Gemini 3.1 Pro (Low)",\\n'
                '        "Gemini 3.5 Flash (High)",\\n'
                '        "Gemini 3.5 Flash (Medium)",\\n'
                '        "Gemini 3.5 Flash (Low)",\\n'
                '        "Claude Opus 4.6 (Thinking)",\\n'
                '        "Claude Sonnet 4.6 (Thinking)",\\n'
                '        "GPT-OSS 120B (Medium)",\\n'
                '    ],\\n',
                "model list",
            ),
            (
                '    ProviderEntry("copilot-acp",    "GitHub Copilot ACP",       "GitHub Copilot ACP (Spawns copilot --acp --stdio)"),\\n',
                '    ProviderEntry("copilot-acp",    "GitHub Copilot ACP",       "GitHub Copilot ACP (Spawns copilot --acp --stdio)"),\\n'
                '    ProviderEntry("antigravity",    "Antigravity CLI",          "Antigravity CLI (Spawns agy --prompt for Gemini/Claude models)"),\\n',
                "canonical provider",
            ),
            (
                '    "copilot-acp-agent": "copilot-acp",\\n',
                '    "copilot-acp-agent": "copilot-acp",\\n'
                '    "agy": "antigravity",\\n'
                '    "antigravity-cli": "antigravity",\\n',
                "provider aliases",
            ),
        ],
    )

    patch_file(
        root / "hermes_cli" / "model_switch.py",
        [
            (
                '        if overlay.auth_type == "aws_sdk":\\n'
                '            has_creds = _has_aws_sdk_creds_for_listing(hermes_slug)\\n'
                '        elif overlay.extra_env_vars:\\n',
                '        if overlay.auth_type == "aws_sdk":\\n'
                '            has_creds = _has_aws_sdk_creds_for_listing(hermes_slug)\\n'
                '        elif overlay.auth_type == "external_process":\\n'
                '            try:\\n'
                '                from hermes_cli.auth import get_auth_status\\n\\n'
                '                has_creds = bool(get_auth_status(hermes_slug).get("logged_in"))\\n'
                '            except Exception:\\n'
                '                has_creds = False\\n'
                '        elif overlay.extra_env_vars:\\n',
                "external process auth status",
            ),
            (
                '        if hermes_slug in {"openai-codex", "copilot", "copilot-acp"}:\\n',
                '        if hermes_slug in {"openai-codex", "copilot", "copilot-acp", "antigravity"}:\\n',
                "model discovery provider set",
            ),
        ],
    )

    patch_file(
        root / "hermes_cli" / "auth.py",
        [
            (
                'DEFAULT_COPILOT_ACP_BASE_URL = "acp://copilot"\\n',
                'DEFAULT_COPILOT_ACP_BASE_URL = "acp://copilot"\\nDEFAULT_ANTIGRAVITY_BASE_URL = "acp://antigravity"\\n',
                "antigravity base url constant",
            ),
            (
                '    "copilot-acp": ProviderConfig(\\n'
                '        id="copilot-acp",\\n'
                '        name="GitHub Copilot ACP",\\n'
                '        auth_type="external_process",\\n'
                '        inference_base_url=DEFAULT_COPILOT_ACP_BASE_URL,\\n'
                '        base_url_env_var="COPILOT_ACP_BASE_URL",\\n'
                '    ),\\n',
                '    "copilot-acp": ProviderConfig(\\n'
                '        id="copilot-acp",\\n'
                '        name="GitHub Copilot ACP",\\n'
                '        auth_type="external_process",\\n'
                '        inference_base_url=DEFAULT_COPILOT_ACP_BASE_URL,\\n'
                '        base_url_env_var="COPILOT_ACP_BASE_URL",\\n'
                '    ),\\n'
                '    "antigravity": ProviderConfig(\\n'
                '        id="antigravity",\\n'
                '        name="Antigravity CLI",\\n'
                '        auth_type="external_process",\\n'
                '        inference_base_url=DEFAULT_ANTIGRAVITY_BASE_URL,\\n'
                '        base_url_env_var="ANTIGRAVITY_BASE_URL",\\n'
                '    ),\\n',
                "auth provider registry",
            ),
            (
                '        "github-copilot-acp": "copilot-acp", "copilot-acp-agent": "copilot-acp",\\n',
                '        "github-copilot-acp": "copilot-acp", "copilot-acp-agent": "copilot-acp",\\n'
                '        "agy": "antigravity", "antigravity-cli": "antigravity",\\n',
                "auth provider aliases",
            ),
            (
                '    if target == "copilot-acp":\\n        return get_external_process_provider_status(target)\\n',
                '    if target in {"copilot-acp", "antigravity"}:\\n        return get_external_process_provider_status(target)\\n',
                "auth status dispatcher",
            ),
        ],
    )
    patch_auth_external_process(root / "hermes_cli" / "auth.py")

    subprocess.run([sys.executable, "-m", "py_compile", str(client_path)], check=True)
    print(f"Installed Antigravity provider into {root}")
    print("Restart Hermes Desktop, then select provider: Antigravity CLI.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hermes-root", default="~/.hermes/hermes-agent")
    parser.add_argument("--skip-agy-smoke", action="store_true")
    args = parser.parse_args()
    install(Path(args.hermes_root), skip_smoke=args.skip_agy_smoke)


if __name__ == "__main__":
    main()
