# initgap | Kubernetes Pod scheduling request

Ordinary init stages are sequential. Adding both at once would incorrectly report 1300m CPU.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 100m CPU, 50 MiB memory.
Pod overhead: 0m CPU, 0 MiB memory.

1. once: 800m CPU, 50 MiB memory. Running at this step: 800m CPU, 50 MiB memory.
2. once: 500m CPU, 40 MiB memory. Running at this step: 500m CPU, 40 MiB memory.

Steady stage: 100m CPU, 50 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 800m CPU, 50 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
