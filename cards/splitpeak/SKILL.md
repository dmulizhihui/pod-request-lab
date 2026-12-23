# splitpeak | Kubernetes Pod scheduling request

One step has the highest CPU request and a different step has the highest memory request. Picking a single winning step loses one of these constraints.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 380m CPU, 452 MiB memory.
Pod overhead: 15m CPU, 20 MiB memory.

1. once: 950m CPU, 10 MiB memory. Running at this step: 950m CPU, 10 MiB memory.
2. once: 60m CPU, 830 MiB memory. Running at this step: 60m CPU, 830 MiB memory.

Steady stage: 380m CPU, 452 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 965m CPU, 850 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
