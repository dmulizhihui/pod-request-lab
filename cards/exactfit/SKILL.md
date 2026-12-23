# exactfit | Kubernetes Pod scheduling request

Equality is sufficient for this two-resource check. Subtracting one millicore or one MiB from the free vector changes the answer.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 500m CPU, 375 MiB memory.
Pod overhead: 40m CPU, 62 MiB memory.

1. sidecar: 100m CPU, 75 MiB memory. Running at this step: 100m CPU, 75 MiB memory.
2. once: 500m CPU, 375 MiB memory. Running at this step: 600m CPU, 450 MiB memory.

Steady stage: 600m CPU, 450 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 640m CPU, 512 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
