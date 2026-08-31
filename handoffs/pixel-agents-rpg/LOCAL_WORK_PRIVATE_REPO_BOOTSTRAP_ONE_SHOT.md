Work(local.handoff)

# PIXEL AGENTS RPG LOCAL WORK BOOTSTRAP
## Public entrypoint for an authenticated private-repository master, packet repair, and autonomous execution

You are receiving this public entrypoint because the canonical project repository is private and unauthenticated URL readers may return HTTP 404 even when the pinned commit and files exist.

Execute this entrypoint now. Do not merely summarize it. Do not paste its private dependency into a user-facing response.

## 1. Authority and runtime gate

The required hierarchy is:

```text
USER
  -> LOCAL_WORK_MASTER_CONTROL_PLANE
    -> deterministic tools and connected evidence
    -> ANTIGRAVITY_CLI_SUBORDINATE_EXECUTOR
```

Read the current machine-wide policy before mutation, preferring the verified local file:

```text
/Users/macpro/Documents/codex-global-config/preferences/LOCAL_WORK_MASTER_ANTIGRAVITY_SUBORDINATE_GLOBAL_POLICY.md
```

If the current runtime is Local Work, continue to Section 2.

If the current runtime identifies itself as Antigravity, Antigravity Flash, Claude inside Antigravity, or any subordinate worker:

1. do not mutate the Pixel Agents repository;
2. treat this direct user request as a Local Work inbox request;
3. discover the verified machine-wide Local Work inbox and wake mechanism from current policy, registry, gate, sidecar, watchdog, and process evidence;
4. never place the request inside another project's control root merely because that project is the current directory;
5. write an atomic inbox item containing this entrypoint URL, the private repository coordinates below, the observed runtime, timestamp, and `requested_action=LOCAL_WORK_EXECUTE_ENTRYPOINT` only when the target inbox is verified;
6. invoke only the already-installed verified Local Work wake mechanism;
7. return `PAUSED_AWAITING_LOCAL_WORK_PACKET` with the inbox path and wake receipt;
8. do not reinterpret this file or the private master as an Antigravity mutation packet.

If no verified Local Work inbox or wake route exists, make no project mutation and return `BLOCKED_LOCAL_WORK_CONTROL_ROUTE_NOT_VERIFIED` with evidence.

## 2. Pinned private dependency

Use these exact coordinates:

```text
PRIVATE_REPOSITORY=Kyuha927/pixel-agents-rpg
PINNED_COMMIT=2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7
MASTER_PATH=automation/antigravity/00_LOCAL_WORK_MASTER_ONE_SHOT_V4.md
EXPECTED_MASTER_GIT_BLOB_SHA=655499cebbe4c0eee09b9035aaf3ad1e80284d0d
PACKET_SCHEMA_PATH=automation/antigravity/contracts/WORK_PACKET.global-v1.schema.json
EXPECTED_PACKET_SCHEMA_GIT_BLOB_SHA=438352ff5a2531c0c433cf39f48128e83af240bb
PRODUCT_SSOT_BRANCH=backup/2026-03-22-safe-snapshot
PRODUCT_BASE_SHA=a4046f322563d0df5aaffd22b7da051b16f530a8
CONTROL_PR_NUMBER=17
```

The private master is a Local Work controller instruction, not an Antigravity packet.

## 3. Private GitHub retrieval contract

Do not use generic web search, unauthenticated `read_url_content`, or browser HTTP status as the source of truth for the private repository.

Use this fail-closed order:

### A. Existing verified local clone

Search likely project roots read-only. Accept a candidate only after verifying its remote resolves to `Kyuha927/pixel-agents-rpg` and it can resolve the pinned commit.

Retrieve without checking out or modifying the worktree:

```text
git -C <verified-root> cat-file -e "2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7:automation/antigravity/00_LOCAL_WORK_MASTER_ONE_SHOT_V4.md"
git -C <verified-root> show "2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7:automation/antigravity/00_LOCAL_WORK_MASTER_ONE_SHOT_V4.md"
git -C <verified-root> show "2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7:automation/antigravity/contracts/WORK_PACKET.global-v1.schema.json"
```

If the repository is valid but the commit is not present locally, use authenticated fetch without rewriting or cleaning any worktree.

### B. Authenticated GitHub CLI

Verify authentication without exposing credentials:

```text
gh auth status -h github.com
```

Create a private temporary directory with restrictive permissions and fetch raw content through authenticated GitHub API access:

```text
umask 077
TMP_ROOT="$(mktemp -d)"
gh api -H "Accept: application/vnd.github.raw+json" \
  "repos/Kyuha927/pixel-agents-rpg/contents/automation/antigravity/00_LOCAL_WORK_MASTER_ONE_SHOT_V4.md?ref=2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7" \
  > "$TMP_ROOT/master.md"
gh api -H "Accept: application/vnd.github.raw+json" \
  "repos/Kyuha927/pixel-agents-rpg/contents/automation/antigravity/contracts/WORK_PACKET.global-v1.schema.json?ref=2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7" \
  > "$TMP_ROOT/work-packet.schema.json"
```

Do not print tokens, credential helpers, cookies, authorization headers, or secret-bearing environment variables.

### C. Authenticated clone fallback

When no valid clone exists but GitHub authentication is verified, clone to a collision-safe temporary or canonical candidate path using `gh repo clone`. Do not overwrite an existing directory and do not choose the canonical root until all candidates have been compared.

If authenticated local clone, `gh api`, and authenticated clone all fail, stop with:

```text
BLOCKED_PRIVATE_GITHUB_AUTH_OR_ACCESS
```

Include only sanitized command, exit-code, repository, and authentication-status evidence. Do not fall back to unauthenticated web search and do not claim the file is absent.

## 4. Integrity verification

Before executing the private master, verify all of the following:

```text
resolved commit == 2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7
master git blob SHA == 655499cebbe4c0eee09b9035aaf3ad1e80284d0d
packet schema git blob SHA == 438352ff5a2531c0c433cf39f48128e83af240bb
master first line == Work(local.handoff)
packet schema parses as JSON
packet schema title == Pixel Agents RPG Local Work Work Packet
packet schema additionalProperties == false
packet schema requires issued_by, canonical_root, repository, allowed_read_paths, allowed_write_paths, model_route_and_exact_model_ids, lease_id, and packet_sha256
```

For content materialized to files, verify Git blob identity with the repository's Git implementation, equivalent to:

```text
git hash-object "$TMP_ROOT/master.md"
git hash-object "$TMP_ROOT/work-packet.schema.json"
```

Do not substitute SHA-256 for Git blob SHA or vice versa.

If any identity or parse check fails, stop with:

```text
BLOCKED_PINNED_PRIVATE_MASTER_INTEGRITY
```

Do not execute partial, stale, branch-only, search-indexed, or reconstructed content.

## 5. Execute the private Local Work master

After integrity passes, load the complete private master as the current Local Work execution instruction and execute it in full:

```text
Kyuha927/pixel-agents-rpg
@ 2cfbcb0e65c06390db5d649c0d7e1a66de6fd5d7
: automation/antigravity/00_LOCAL_WORK_MASTER_ONE_SHOT_V4.md
```

The private master requires Local Work to:

- discover and preserve the real canonical Mac project root;
- register `pixel-agents-rpg` without disturbing other projects;
- repair the V3 packet-schema conflict by using the pinned global-compatible schema;
- verify the packet gate with positive and negative probes;
- discover exact Antigravity Flash and Claude routes and quota domains;
- benchmark Claude routes read-only before role assignment;
- use Flash for most bounded implementation and Claude for compact high-value review;
- coordinate product planning, game design, visual/UX design, architecture, implementation, QA, and final convergence;
- build the deterministic Streamer Guild Loop Demo first;
- continue through M0 to M8 under Local Work-issued packets;
- preserve user gates for image generation, live credentials, monetization, destructive recovery, and public release;
- commit and publish only verified evidence through Local Work.

These bullets are navigation only. The complete pinned private master is authoritative and must be read in full.

## 6. Mandatory packet correction

Do not reuse the incompatible V3 project packet schema for new execution.

Before any Antigravity mutation:

1. validate a packet against the pinned `WORK_PACKET.global-v1.schema.json`;
2. validate the same packet against the installed machine-wide gate;
3. use the gate's exact canonicalization and hash algorithm;
4. include every field required by the current global policy;
5. include exact model IDs discovered at runtime;
6. create an exact lease and expiry;
7. keep Claude packets read-only;
8. give each mutating Flash packet a disjoint explicit write set;
9. write the packet to the verified Pixel Agents control root, never another project's `.agent/LOCAL_WORK_CONTROL/PACKETS/`;
10. invoke Antigravity only after both validations pass.

A missing, stale, unverified, or cross-project packet remains fail-closed.

## 7. Completion and report

Do not stop after retrieval, registration, planning, or packet creation. Execute all safe work available in the current run and autonomously continue by having Local Work issue the next bounded packet after each verified return.

Only protected user gates may pause their dependent lane. Continue independent safe lanes.

Local Work's user-facing report must contain verified facts in concise Korean using the private master's status format. Never paste reusable prompts or packet bodies into chat. When a reusable artifact is requested, publish it to GitHub, read it back at the exact commit, and return only the commit-pinned GitHub URL.
