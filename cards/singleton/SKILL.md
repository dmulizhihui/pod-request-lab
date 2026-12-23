# singleton | Kubernetes Pod scheduling request

The sandbox overhead applies even when there are no init containers. It enters once for the Pod.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 100m CPU, 70 MiB memory.
Pod overhead: 5m CPU, 9 MiB memory.


Steady stage: 100m CPU, 70 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 105m CPU, 79 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
