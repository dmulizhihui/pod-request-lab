# steady | Kubernetes Pod scheduling request

Add both application requests and both persistent helpers. Only the ordinary init leaves before the steady stage.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 510m CPU, 220 MiB memory + 65m CPU, 42 MiB memory.
Pod overhead: 0m CPU, 0 MiB memory.

1. once: 85m CPU, 90 MiB memory. Running at this step: 85m CPU, 90 MiB memory.
2. sidecar: 105m CPU, 45 MiB memory. Running at this step: 105m CPU, 45 MiB memory.
3. sidecar: 140m CPU, 75 MiB memory. Running at this step: 245m CPU, 120 MiB memory.

Steady stage: 820m CPU, 382 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 820m CPU, 382 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
