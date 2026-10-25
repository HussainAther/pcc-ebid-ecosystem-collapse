import numpy as np
from pcc_ebid_ecosystem_collapse.model import Params, simulate
from pcc_ebid_ecosystem_collapse.metrics import entropy, entropy_deficit, classify_regime

def test_reproducible():
    _,a=simulate(Params(seed=4)); _,b=simulate(Params(seed=4)); assert np.allclose(a,b)

def test_state_positive():
    _,x=simulate(Params(harvest=1.2,control=.2)); assert np.all(np.isfinite(x)); assert np.all(x>0)

def test_uniform_entropy_high():
    vals=np.linspace(0,1.5,2400,endpoint=False); assert entropy_deficit(vals,bins=24)<0.05

def test_pressure_can_worsen_regime():
    t,a=simulate(Params(harvest=.15,control=.7,noise=0,seed=1)); t,b=simulate(Params(harvest=1.1,control=.2,noise=0,seed=1));
    order={"resilient":0,"stressed":1,"degraded":2,"collapsed":3}; assert order[classify_regime(t,b)]>order[classify_regime(t,a)]
