from dataclasses import dataclass
import numpy as np

@dataclass
class Params:
    r: float = 1.0
    K: float = 1.0
    harvest: float = 0.20
    control: float = 0.65
    noise: float = 0.03
    dt: float = 0.02
    t_end: float = 120.0
    x0: float = 0.82
    seed: int = 0


def simulate(p: Params):
    """Stochastic logistic resource with saturating harvest and restorative feedback.

    PCC interpretation:
      Pressure = harvest
      Chaos = environmental multiplicative noise
      Control = density-restoring feedback that reduces effective harvest near depletion
    """
    rng = np.random.default_rng(p.seed)
    n = int(p.t_end / p.dt) + 1
    t = np.linspace(0.0, p.t_end, n)
    x = np.empty(n, dtype=float)
    x[0] = np.clip(p.x0, 1e-6, p.K)
    for i in range(n - 1):
        xi = x[i]
        # restorative control weakens extraction when stock becomes scarce
        effective_h = p.harvest * xi / (xi + p.control + 1e-12)
        drift = p.r * xi * (1.0 - xi / p.K) - effective_h
        diffusion = p.noise * xi * rng.normal() * np.sqrt(p.dt)
        x[i + 1] = np.clip(xi + drift * p.dt + diffusion, 1e-8, 1.5 * p.K)
    return t, x
