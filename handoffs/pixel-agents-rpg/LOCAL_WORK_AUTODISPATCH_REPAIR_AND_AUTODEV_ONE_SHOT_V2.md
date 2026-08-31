Work(local.handoff)

# PIXEL AGENTS LOCAL WORK AUTODISPATCH REPAIR + AUTODEV ENTRYPOINT V2
## Public one-shot entrypoint for first-run Local Work installation and later Antigravity wake requests

Execute this entrypoint now. Do not merely summarize it.

## 1. Intended operating rule

The first execution must occur in the real Local Work controller. That first run installs and proves the missing machine-wide inbox consumer and then starts Pixel Agents development.

After the dispatcher has passed its live probes, the same entrypoint may be sent to Antigravity. Antigravity must then submit a bounded request to the verified dispatcher, receive a Local Work acknowledgement, and remain a subordinate worker.

Never treat `PAUSED_AWAITING_LOCAL_WORK_PACKET` without a verified Local Work acknowledgement as success.

## 2. Runtime identity gate

Identify the current runtime from actual process, instruction, wrapper, and policy evidence.

### When current runtime is Local Work

Continue to Section 3. Retrieve, verify, and execute the private canonical one-shot in full.

### When current runtime is Antigravity, Antigravity Flash, or Claude inside Antigravity

Do not mutate the Pixel Agents repository or the Local Work control plane.

Verify all of the following before attempting a wake:

```text
/Users/macpro/.local-work/antigravity-control/runtime/LOCAL_WORK_RUNTIME.json
/Users/macpro/.local-work/antigravity-control/bin/local_work_wake.sh
/Users/macpro/.local-work/antigravity-control/bin/local_work_inbox_dispatcher.py
/Users/macpro/.local-work/antigravity-control/state/dispatch.sqlite3
LaunchAgent com.localwork.antigravity-control.dispatcher
```

Require exact hashes and `status=VERIFIED` in the runtime manifest. Verify the LaunchAgent with the current supported `launchctl` interface.

If the verified dispatcher exists:

1. reuse the known pending Pixel Agents request when it is still authoritative, otherwise create one schema-valid global inbox event with a new request ID;
2. use the verified `local_work_wake.sh` only;
3. wait a bounded time for an ACK or BLOCKED receipt;
4. report the receipt path and request state;
5. do not interpret the private master as an Antigravity packet;
6. do not begin mutation until Local Work later issues a valid packet.

If the dispatcher or verified Local Work runner is absent, do not write another event into an unconsumed queue and do not return a vague pause. Return exactly:

```text
BLOCKED_RUN_THIS_LINK_IN_LOCAL_WORK_ONCE
```

Include sanitized evidence showing which required dispatcher component is absent.

### Unknown runtime

Make no mutation and return:

```text
BLOCKED_RUNTIME_IDENTITY_NOT_LOCAL_WORK_OR_ANTIGRAVITY
```

## 3. Private canonical control prompt

Use these exact coordinates:

```text
PRIVATE_REPOSITORY=Kyuha927/codex-global-config
PINNED_COMMIT=7970865446ab01500488e16e624e0142c319466d
CANONICAL_PATH=prompts/LOCAL_WORK_AUTODISPATCH_AND_PIXEL_AGENTS_AUTODEV_ONE_SHOT_V1.md
EXPECTED_GIT_BLOB_SHA=9174286ba7df5b3ade1d9a929ec112e15b11c3d8
EXPECTED_FIRST_LINE=Work(local.handoff)
```

The canonical prompt repairs the machine-wide Local Work wake chain, consumes the pending request, registers Pixel Agents, validates the packet gate, discovers exact Flash and Claude routes, issues the first packet, verifies the return, and creates the next packet state.

## 4. Authenticated retrieval order

Do not use unauthenticated browser status or generic web search as evidence for this private repository.

Use this order:

### A. Verified local clone

Accept a local clone only after its remote resolves to `Kyuha927/codex-global-config` and it can resolve the pinned commit.

Retrieve without modifying its worktree:

```text
git -C <verified-clone> cat-file -e "7970865446ab01500488e16e624e0142c319466d:prompts/LOCAL_WORK_AUTODISPATCH_AND_PIXEL_AGENTS_AUTODEV_ONE_SHOT_V1.md"
git -C <verified-clone> show "7970865446ab01500488e16e624e0142c319466d:prompts/LOCAL_WORK_AUTODISPATCH_AND_PIXEL_AGENTS_AUTODEV_ONE_SHOT_V1.md"
```

### B. Authenticated GitHub CLI

Verify authentication without exposing credentials:

```text
gh auth status -h github.com
```

Fetch raw content into a private temporary directory:

```text
umask 077
TMP_ROOT="$(mktemp -d)"
gh api -H "Accept: application/vnd.github.raw+json" \
  "repos/Kyuha927/codex-global-config/contents/prompts/LOCAL_WORK_AUTODISPATCH_AND_PIXEL_AGENTS_AUTODEV_ONE_SHOT_V1.md?ref=7970865446ab01500488e16e624e0142c319466d" \
  > "$TMP_ROOT/local-work-autodispatch.md"
```

### C. Authenticated clone fallback

Use a collision-safe temporary clone only when no verified clone exists and authenticated API retrieval is unavailable.

If all authenticated retrieval methods fail, return:

```text
BLOCKED_PRIVATE_GITHUB_AUTH_OR_ACCESS
```

Do not paste or reconstruct the private prompt as a fallback.

## 5. Integrity verification

Before execution, verify:

```text
resolved commit == 7970865446ab01500488e16e624e0142c319466d
Git blob SHA == 9174286ba7df5b3ade1d9a929ec112e15b11c3d8
first line == Work(local.handoff)
content is complete UTF-8 text
```

For a materialized file, verify the Git blob identity with the installed Git implementation, equivalent to:

```text
git hash-object "$TMP_ROOT/local-work-autodispatch.md"
```

If any check fails, return:

```text
BLOCKED_PINNED_LOCAL_WORK_PROMPT_INTEGRITY
```

Do not execute partial, stale, branch-only, or search-indexed content.

## 6. Execute the canonical one-shot

When the current runtime is Local Work and integrity passes, load the complete pinned private file as the current execution instruction and execute it in full.

It must not stop after creating files. It must perform live dispatcher probes, process the pending Pixel Agents event, verify the private project master, register the project, issue the first valid Local Work packet, verify Antigravity's return when the runtime permits, and record the next packet or exact protected gate.

Known pending event:

```text
/Users/macpro/.local-work/antigravity-control/INBOX/20260831T100959Z_718e4dcb-0cc1-419c-b854-07ac1bbb4037.json
```

Known Pixel Agents target:

```text
REPOSITORY=Kyuha927/pixel-agents-rpg
CONTROL_COMMIT=2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7
CONTROL_MASTER=automation/antigravity/00_LOCAL_WORK_MASTER_ONE_SHOT_V4.md
CONTROL_MASTER_GIT_BLOB_SHA=655499cebbe4c0eee09b9035aaf3ad1e80284d0d
PROJECT_PACKET_SCHEMA=automation/antigravity/contracts/WORK_PACKET.global-v1.schema.json
PROJECT_PACKET_SCHEMA_GIT_BLOB_SHA=438352ff5a2531c0c433cf39f48128e83af240bb
PRODUCT_BASE_SHA=a4046f322563d0df5aaffd22b7da051b16f530a8
```

## 7. Strict result contract

A successful first run must prove:

```text
verified Local Work runtime
verified noninteractive runner, or exact honest blocker
loaded global inbox dispatcher
valid event acknowledged exactly once
invalid and duplicate event handling
private prompt integrity
Pixel Agents canonical root
project registry entry
packet-gate positive and negative probes
first Local Work packet
Antigravity return or exact runtime blocker
Local Work independent verification
next packet or protected gate
restart recovery
```

Do not report success based only on an INBOX file, a wake metadata file, a LaunchAgent plist, or Antigravity prose.

Use the private canonical prompt's Korean status format for the final report. Do not paste reusable prompts into the user-facing response.
