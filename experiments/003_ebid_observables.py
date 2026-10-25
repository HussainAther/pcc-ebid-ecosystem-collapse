from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
from pcc_ebid_ecosystem_collapse.model import Params, simulate
from pcc_ebid_ecosystem_collapse.metrics import rolling_metric, collapse_time
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/"outputs"
p=Params(harvest=0.25,control=0.65,noise=0.03,seed=21,t_end=140)
t,x=simulate(p)
# impose a gradual pressure ramp in-place using segmented simulations for a known stress test
segments=[]; cur=x[0]; offset=0.0
for k,h in enumerate(np.linspace(.25,1.05,12)):
    ts,xs=simulate(Params(harvest=float(h),control=.55,noise=.03,seed=100+k,t_end=12,x0=float(cur)))
    segments.append((ts+offset,xs)); offset+=12; cur=xs[-1]
t=np.concatenate([a if i==0 else a[1:] for i,(a,b) in enumerate(segments)])
x=np.concatenate([b if i==0 else b[1:] for i,(a,b) in enumerate(segments)])
rm=rolling_metric(t,x,window=12,step=1)
ct=collapse_time(t,x)
with open(OUT/"results"/"ebid_observables.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["time","entropy_deficit","variance"]);w.writerows(rm)
fig=plt.figure(figsize=(8,5));plt.plot(t,x,label="stock");
if np.isfinite(ct): plt.axvline(ct,ls="--",label="collapse")
plt.xlabel("time");plt.ylabel("stock");plt.legend();plt.tight_layout();fig.savefig(OUT/"figures"/"ramp_stock.png",dpi=160);plt.close(fig)
fig=plt.figure(figsize=(8,5));plt.plot(rm[:,0],rm[:,1],label="entropy deficit");plt.plot(rm[:,0],rm[:,2],label="variance");
if np.isfinite(ct): plt.axvline(ct,ls="--")
plt.legend();plt.tight_layout();fig.savefig(OUT/"figures"/"ebid_observables.png",dpi=160);plt.close(fig)
print("collapse_time",ct,"max_entropy_deficit",float(rm[:,1].max()),"max_variance",float(rm[:,2].max()))
