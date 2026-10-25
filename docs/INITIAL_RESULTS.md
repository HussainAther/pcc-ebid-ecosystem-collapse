# Initial Results - v1

## Regime coverage

A 13 x 13 Pressure-Control sweep produced 169 simulations:

- resilient: 62
- stressed: 16
- degraded: 1
- collapsed: 90

This confirms that the starter model crosses a genuine viability boundary rather than remaining in one qualitative regime.

## Pressure ramp

The seeded gradual-harvest ramp crossed the independently defined persistent low-stock threshold at approximately **t = 80.26**.

The maximum rolling entropy deficit in this run reached approximately `log(24) = 3.178`, while the maximum rolling variance was approximately `0.00567`.

The saturation of entropy deficit near its mathematical maximum is itself a warning: once the stock trajectory becomes trapped near a narrow depleted state, entropy deficit can be very large even though it does not encode proximity-to-transition in a unique way.

## Noise falsification

With harvest fixed at 0.16 and control fixed at 0.85, 20 seeded trials were run at each noise level.

| Noise | Mean entropy deficit | Collapsed / 20 | Resilient / 20 |
|---:|---:|---:|---:|
| 0.01 | 3.178 | 0 | 20 |
| 0.03 | 2.693 | 0 | 20 |
| 0.07 | 1.997 | 0 | 20 |
| 0.12 | 1.509 | 0 | 20 |
| 0.18 | 1.128 | 0 | 20 |

Entropy changes markedly without any collapse. Therefore entropy deficit is **not collapse-specific** in v1.

## Current interpretation

The strongest supported conclusion is negative/conditional:

> EBID-style entropy deficit captures changes in ecological state occupancy, but v1 does not establish it as an early-warning observable for ecological tipping.

A stronger v2 should calibrate warning thresholds on separate resilient trajectories and compare against critical-slowing-down baselines.
