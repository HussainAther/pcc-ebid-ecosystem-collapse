import numpy as np


def entropy(values, bins=24, lo=0.0, hi=1.5):
    hist, _ = np.histogram(values, bins=bins, range=(lo, hi))
    p = hist.astype(float)
    if p.sum() == 0:
        return 0.0
    p /= p.sum()
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


def entropy_deficit(values, bins=24):
    h = entropy(values, bins=bins)
    return float(np.log(bins) - h)


def rolling_metric(t, x, window=12.0, step=1.0, bins=24):
    out = []
    start = float(t[0] + window)
    cur = start
    while cur <= t[-1] + 1e-12:
        mask = (t > cur - window) & (t <= cur)
        xv = x[mask]
        if len(xv) >= 10:
            out.append((cur, entropy_deficit(xv, bins=bins), float(np.var(xv))))
        cur += step
    return np.asarray(out, dtype=float)


def collapse_time(t, x, threshold=0.12, persistence=4.0):
    dt = t[1] - t[0]
    need = max(1, int(persistence / dt))
    low = x < threshold
    run = 0
    for i, flag in enumerate(low):
        run = run + 1 if flag else 0
        if run >= need:
            return float(t[i - need + 1])
    return np.nan


def classify_regime(t, x):
    ct = collapse_time(t, x)
    if np.isfinite(ct):
        return "collapsed"
    tail = x[int(0.75 * len(x)):]
    m = float(np.mean(tail))
    if m < 0.25:
        return "degraded"
    if m < 0.55:
        return "stressed"
    return "resilient"
