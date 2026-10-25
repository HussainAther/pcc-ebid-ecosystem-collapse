# Falsification Plan

## PCC hypothesis

Ecological viability depends jointly on extraction Pressure, environmental Chaos, and restorative Control; the same extraction pressure can be sustainable or collapsing depending on control strength.

## EBID hypothesis

Entropy-derived trajectory observables may contain information about approaching ecological state transitions.

## Independent ground truth

Collapse is defined as stock remaining below `0.12` for at least `4.0` model time units. This definition does not use entropy.

## Falsifiers / weakeners

1. Entropy changes substantially while the ecosystem remains resilient.
2. Collapse occurs without a useful pre-collapse entropy warning.
3. Variance, autocorrelation, recovery rate, or another standard early-warning statistic consistently outperforms EBID on held-out trials.
4. Apparent EBID performance disappears under changes in histogram bins, rolling-window length, initial state, or noise amplitude.
5. The Pressure-Control phase boundary vanishes under modest model changes.

The v1 noise experiment already demonstrates item 1.
