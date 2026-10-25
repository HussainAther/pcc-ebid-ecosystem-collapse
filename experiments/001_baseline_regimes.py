from pathlib import Path
import csv
import matplotlib.pyplot as plt
from pcc_ebid_ecosystem_collapse.model import Params, simulate
from pcc_ebid_ecosystem_collapse.metrics import classify_regime, collapse_time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
rows=[]
fig=plt.figure(figsize=(8,5))
for label,h,c in [("resilient",0.10,0.15),("stressed",0.35,0.20),("degraded",0.60,0.55),("collapsed",0.35,0.15)]:
    t,x=simulate(Params(harvest=h,control=c,noise=0.02,seed=7))
    reg=classify_regime(t,x)
    ct=collapse_time(t,x)
    rows.append([label,h,c,reg,float(x[-1]),ct])
    plt.plot(t,x,label=f"{label}: {reg}")
plt.axhline(0.12,ls="--",lw=1)
plt.xlabel("time"); plt.ylabel("normalized stock"); plt.legend(); plt.tight_layout()
fig.savefig(OUT/"figures"/"baseline_regimes.png",dpi=160); plt.close(fig)
with open(OUT/"results"/"baseline_regimes.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["requested","harvest","control","observed","final_stock","collapse_time"]); w.writerows(rows)
for r in rows: print(r)
