from pathlib import Path
import csv
import numpy as np
from pcc_ebid_ecosystem_collapse.model import Params, simulate
from pcc_ebid_ecosystem_collapse.metrics import entropy_deficit, classify_regime
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/"outputs"
rows=[]
for noise in [0.01,0.03,0.07,0.12,0.18]:
    vals=[]; regs=[]
    for seed in range(20):
        t,x=simulate(Params(harvest=.16,control=.85,noise=noise,seed=seed,t_end=100))
        vals.append(entropy_deficit(x[int(.5*len(x)):]))
        regs.append(classify_regime(t,x))
    rows.append([noise,float(np.mean(vals)),sum(r=="collapsed" for r in regs),sum(r=="resilient" for r in regs)])
with open(OUT/"results"/"falsification_noise.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["noise","mean_entropy_deficit","collapsed_trials","resilient_trials"]);w.writerows(rows)
for r in rows: print(r)
