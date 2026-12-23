# warmstart | Kubernetes Pod scheduling request

A node with 1000m CPU and 512 MiB free clears this resource check with 80m CPU left. Compare earlyproxy. Both use the same containers and identical steady demand. Only the order changes.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 320m CPU, 256 MiB memory + 80m CPU, 64 MiB memory.
Pod overhead: 20m CPU, 12 MiB memory.

1. once: 900m CPU, 48 MiB memory. Running at this step: 900m CPU, 48 MiB memory.
2. sidecar: 200m CPU, 96 MiB memory. Running at this step: 200m CPU, 96 MiB memory.

Steady stage: 600m CPU, 416 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 920m CPU, 428 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
