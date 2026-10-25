from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
from pcc_ebid_ecosystem_collapse.model import Params, simulate
from pcc_ebid_ecosystem_collapse.metrics import classify_regime

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"outputs"
harvests=np.linspace(0.10,1.20,13); controls=np.linspace(0.15,0.95,13)
rows=[]; code={"resilient":0,"stressed":1,"degraded":2,"collapsed":3}; z=np.zeros((len(controls),len(harvests)))
for i,c in enumerate(controls):
    for j,h in enumerate(harvests):
        t,x=simulate(Params(harvest=float(h),control=float(c),noise=0.025,seed=11,t_end=100))
        reg=classify_regime(t,x); z[i,j]=code[reg]
        rows.append([h,c,reg,float(np.mean(x[int(.75*len(x)):]))])
with open(OUT/"results"/"pcc_sweep.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["pressure_harvest","control","regime","tail_mean_stock"]);w.writerows(rows)
fig=plt.figure(figsize=(7,5)); plt.imshow(z,origin="lower",aspect="auto",extent=[harvests[0],harvests[-1],controls[0],controls[-1]])
plt.xlabel("Pressure: harvest");plt.ylabel("Control: restorative feedback");plt.colorbar(label="0 resilient,1 stressed,2 degraded,3 collapsed");plt.tight_layout();fig.savefig(OUT/"figures"/"pcc_sweep.png",dpi=160);plt.close(fig)
from collections import Counter
print(Counter(r[2] for r in rows))
