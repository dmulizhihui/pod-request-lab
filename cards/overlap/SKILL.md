# overlap | Kubernetes Pod scheduling request

The first regular init overlaps one proxy. The second overlaps two. Including a later proxy in an earlier step inflates the CPU peak by 90m.

Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.

Applications together: 30m CPU, 42 MiB memory.
Pod overhead: 11m CPU, 6 MiB memory.

1. sidecar: 80m CPU, 90 MiB memory. Running at this step: 80m CPU, 90 MiB memory.
2. once: 800m CPU, 100 MiB memory. Running at this step: 880m CPU, 190 MiB memory.
3. sidecar: 90m CPU, 50 MiB memory. Running at this step: 170m CPU, 140 MiB memory.
4. once: 600m CPU, 554 MiB memory. Running at this step: 770m CPU, 694 MiB memory.

Steady stage: 200m CPU, 182 MiB memory.
Take the maximum per resource across all stages, then add the overhead once.
Effective request: 891m CPU, 700 MiB memory.
Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.
