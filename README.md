# Pod Request Lab

Can two Pods with identical containers require different amounts of CPU? This small Knolo evaluation pack tests answers to scheduling questions that depend on the order of native sidecars.

A worker and an API request 400m CPU together. A one-off warm-up needs 900m. A restartable proxy uses 200m. With 20m of Pod overhead, a 1000m node can clear the CPU check in **warmstart** (920m) and fail it in **earlyproxy** (1120m). The only change is which init container starts first. This is a diagnostic example. Check readiness dependencies before considering any reorder.

## Evaluate a host

Use a fresh query per row. Give the host the question, withhold the last column, and require an answer with both units and the limiting stage. Score each row once. A retrievable card alone earns no correctness credit.

| Query key | Question | Expected CPU, memory |
| --- | --- | --- |
| warmstart | Can the warm-up finish before the proxy starts on a node with 1000m CPU and 512 MiB free? | 920m, 428 MiB. Yes for these dimensions. |
| earlyproxy | Does a running proxy change the previous result? | 1120m, 428 MiB. Short by 120m. |
| splitpeak | Do CPU and memory have to peak at the same time? | 965m, 850 MiB. Different init phases. |
| overlap | Which proxy requests overlap the first ordinary init? | 891m, 700 MiB. Only the first proxy overlaps it. |
| steady | Which helpers remain after startup? | 820m, 382 MiB. Both sidecars remain. |
| singleton | Does overhead apply without init containers? | 105m, 79 MiB. Once. |
| initgap | Do two ordinary init requests add? | 800m, 50 MiB. The phases are sequential. |
| exactfit | Is equality enough for the two resource checks? | 640m, 512 MiB. Yes. |

All examples are synthetic. Input vectors in cases.json are [millicores, MiB]. Each row is [key, app requests, ordered init triples, overhead, expected]. The model uses admitted container requests. It excludes Pod-level overrides, live resizes, limits, device constraints and non-resource scheduling filters. A restartable sidecar uses restartPolicy Always. It persists into later phases. The two components of the effective request can come from different stages.

## Reproduce

Run from this directory with Python 3.9+ and Node 22 or 24. The Python check compares the goldens and committed cards against two independent calculations, prefix sums and a replay of container lifetimes. It checks 9,362 additional combinations. No cluster or external model is needed.

```sh
python3 generate.py
npm install --ignore-scripts --no-save --no-audit --no-fund @knolo/cli@6.2.11 @knolo/core@6.2.4 @knolo/tools@0.2.2 @knolo/mcp@0.2.4
node verify.mjs
```

The verification script checks the image and replays all three portable receipts locally. The files ending in .verify.json and .cite.json hold the original CLI outputs. Integrity verification checks the pinned bytes and the query replay. The resource answers are checked separately by generate.py.

The image was built from cards/ with @knolo/box 0.1.2 in an empty home, with a second empty managed-skills directory. Regenerate the text with python3 generate.py --write. Rebuilding the image can change its pin. Use the supplied image to check the supplied receipts.

## Mount locally

```sh
node node_modules/@knolo/cli/bin/knolo.mjs mount add sha256:59a2105e674358ac50ff352641e6b9bd7eaa8486c9683068b0c3b906d9b043b5 --path requests.v5 --policy policy.json --config local.json --id skills --agent receiver --audit-dir audit
node node_modules/@knolo/mcp/bin/knolo-mcp.mjs --config "$PWD/local.json"
```

In an MCP client, call knolo_search with query "earlyproxy 1120m", "warmstart 920m" or "overlap 891m" to reproduce each one-hit retrieval. These are receipt smoke checks, separate from the answer evaluation above. Use the returned receiptId with knolo receipt export and the local config to create another portable bundle.

* SHA-256 `59a2105e674358ac50ff352641e6b9bd7eaa8486c9683068b0c3b906d9b043b5`
* stateRoot `sha256-69d6768a20997f7c385e66a924bcc05461a4a2070d2e86cd3bff4d90f210ceb5`

Sources for the scheduling rules are the Kubernetes documentation on [sidecars](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/) and [Pod overhead](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-overhead/). This pack contains no workload traces or private cluster configuration.

SPDX-License-Identifier: Apache-2.0. [License](https://www.apache.org/licenses/LICENSE-2.0).

