# PCC/EBID Ecosystem Collapse

Synthetic research benchmark for applying **Pressure-Chaos-Control (PCC)** and **Entropy-Based Instability Dynamics (EBID)** to ecological resilience and collapse.

This repository is a toy-model testbed, not a claim that a single entropy statistic predicts real ecosystem collapse.

## PCC mapping

- **Pressure:** extraction / harvest intensity
- **Chaos:** environmental stochasticity
- **Control:** density-dependent restorative feedback that reduces effective extraction near depletion

The state variable is a normalized ecological stock `x(t)`. Collapse ground truth is defined **independently of entropy** as persistent stock below a fixed viability threshold.

## v1 questions

1. Does the model span resilient, stressed, degraded, and collapsed regimes?
2. How do entropy deficit and ordinary variance behave during a gradual pressure ramp toward collapse?
3. Can environmental noise change entropy without causing collapse?

## Initial results

The 13 x 13 Pressure-Control sweep (169 parameter combinations) produced:

- 62 resilient
- 16 stressed
- 1 degraded
- 90 collapsed

A gradual pressure ramp generated a persistent-collapse time around **80.26 model time units** in the seeded v1 experiment.

The falsification experiment is especially important: with low Pressure and strong Control, increasing environmental noise from `0.01` to `0.18` changed the mean entropy deficit substantially while **0/20 trials collapsed at every tested noise level**. In this observable, greater noise actually reduced entropy deficit because the state occupancy became more broadly distributed.

Therefore v1 supports only the cautious statement:

> entropy-derived observables respond to ecological state organization, but are not specific indicators of ecological collapse.

## Run

```bash
export PYTHONPATH=src
pytest -q
python experiments/001_baseline_regimes.py
python experiments/002_pcc_sweep.py
python experiments/003_ebid_observables.py
python experiments/004_falsification.py
```

Outputs are written to `outputs/results/` and `outputs/figures/`.

## Scientific guardrails

- The model is synthetic and deliberately minimal.
- Collapse is not defined by EBID.
- No ecological management recommendation follows from these simulations.
- A v2 should compare EBID against established early-warning indicators such as autocorrelation, recovery rate, variance, and critical slowing down under held-out calibration.
