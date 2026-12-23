"""Build the public cards and check the request model against an independent event replay."""
import json,itertools,sys
from pathlib import Path
root=Path(__file__).resolve().parent
cases=json.loads((root/"cases.json").read_text(encoding="utf-8-sig"))
explain={
"earlyproxy":"A node with 1000m CPU and 512 MiB free fails the CPU check by 120m. The proxy overlaps the warm-up. Compare warmstart before reordering anything. A dependency can require the proxy to start first.",
"warmstart":"A node with 1000m CPU and 512 MiB free clears this resource check with 80m CPU left. Compare earlyproxy. Both use the same containers and identical steady demand. Only the order changes.",
"splitpeak":"One step has the highest CPU request and a different step has the highest memory request. Picking a single winning step loses one of these constraints.",
"overlap":"The first regular init overlaps one proxy. The second overlaps two. Including a later proxy in an earlier step inflates the CPU peak by 90m.",
"steady":"Add both application requests and both persistent helpers. Only the ordinary init leaves before the steady stage.",
"singleton":"The sandbox overhead applies even when there are no init containers. It enters once for the Pod.",
"initgap":"Ordinary init stages are sequential. Adding both at once would incorrectly report 1300m CPU.",
"exactfit":"Equality is sufficient for this two-resource check. Subtracting one millicore or one MiB from the free vector changes the answer."
}
def model(apps,inits,oh):
    # Prefix sums for persistent init containers, independent component maxima.
    out=[]
    for j in (0,1):
        peak=live=0
        for kind,*pair in inits:
            peak=max(peak,live+pair[j])
            if kind=="sidecar": live+=pair[j]
        out.append(oh[j]+max(peak,live+sum(p[j] for p in apps)))
    return out
def replay(apps,inits,oh):
    # For each phase, enumerate all container lifetimes that contain it.
    n=len(inits)
    spans=[(i,n if t=="sidecar" else i,pair) for i,(t,*pair) in enumerate(inits)]
    spans += [(n,n,a) for a in apps]
    phases=[[sum(v[j] for a,b,v in spans if a<=t<=b) for j in (0,1)] for t in range(n+1)]
    return [max(xs)+o for xs,o in zip(zip(*phases),oh)],phases
def check(ok):
    if not ok: raise ValueError("request model or snapshot disagrees")
def vec(x):return f"{x[0]}m CPU, {x[1]} MiB memory"
def card(name,apps,inits,oh,want):
    got,phases=replay(apps,inits,oh)
    check(want==model(apps,inits,oh)==got)
    lines=[f"# {name} | Kubernetes Pod scheduling request","",explain[name],"",
     "Use container-level requests after admission. Each sidecar is a restartable init with restartPolicy Always. A once step exits before the following step. No Pod-level resource override or in-place resize.","",
     "Applications together: "+" + ".join(map(vec,apps))+".",
     "Pod overhead: "+vec(oh)+".",""]
    for i,(kind,*v) in enumerate(inits):
        lines.append(f"{i+1}. {kind}: {vec(v)}. Running at this step: {vec(phases[i])}.")
    lines+=["","Steady stage: "+vec(phases[-1])+".","Take the maximum per resource across all stages, then add the overhead once.","Effective request: "+vec(want)+".","Only CPU and memory fit are evaluated. Placement can also depend on other scheduler filters.",""]
    return "\n".join(lines)
check(len({r[0] for r in cases})==len(cases))
for case in cases:
    p=root/"cards"/case[0]/"SKILL.md"
    s=card(*case)
    if "--write" in sys.argv:
        p.parent.mkdir(exist_ok=True,parents=True)
        p.write_bytes(s.encode())
    check(p.read_bytes()==s.encode())
check(len(list((root/"cards").glob("*/SKILL.md")))==len(cases))
total=0
for length in range(5):
    choices=list(itertools.product(("sidecar","once"),(0,50),(0,60)))
    for seq in itertools.product(choices,repeat=length):
        for overhead in ([0,0],[7,11]):
            apps=[[15,32],[20,12]]
            check(model(apps,seq,overhead)==replay(apps,seq,overhead)[0])
            total+=1
print(len(cases),"golden cards and",total,"cross-checks passed")
