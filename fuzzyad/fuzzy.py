"""Membership functions, Mamdani inference and centroid defuzzification."""
import numpy as np

# Corners (a, b, c, d): 0 at a, 1 from b to c, 0 at d. Scaled 0..1 universes.
MF = {
    "duration": {"Short": (0, 0, 0.02, 0.25), "Medium": (0.10, 0.40, 0.40, 0.70), "Long": (0.55, 0.75, 1, 1)},
    "src_bytes": {"Low": (0, 0, 0.10, 0.30), "Medium": (0.20, 0.40, 0.40, 0.60), "High": (0.45, 0.65, 1, 1)},
    "dst_bytes": {"Low": (0, 0, 0.10, 0.35), "Medium": (0.25, 0.50, 0.50, 0.75), "High": (0.60, 0.80, 1, 1)},
    "error_rate": {"Low": (0, 0, 0.15, 0.45), "Medium": (0.30, 0.55, 0.55, 0.80), "High": (0.65, 0.90, 1, 1)},
    "protocol_risk": {"Low": (0, 0, 0.20, 0.40), "Medium": (0.25, 0.50, 0.50, 0.75), "High": (0.60, 0.80, 1, 1)},
}
OUT = {"Low": (0, 0, 10, 40), "Medium": (30, 50, 50, 70), "High": (60, 90, 100, 100)}
LEVELS = ("Low", "Medium", "High")
UNIVERSE = np.linspace(0, 100, 201)
NO_RULE_SCORE = 50.0   # if nothing fires, send the record to review (Suspicious)
FIRE_MIN = 0.05        # rules weaker than this are left out of explanations


def trapezoid(x, corners):
    a, b, c, d = corners
    x = np.asarray(x, float)
    left = np.ones_like(x) if a == b else np.clip((x - a) / (b - a), 0, 1)
    right = np.ones_like(x) if c == d else np.clip((d - x) / (d - c), 0, 1)
    return np.minimum(left, right)


def membership(values, var, labels=None):
    """Membership degrees of `values` in each label of input variable `var`."""
    labels = labels or tuple(MF[var])
    return [trapezoid(values, MF[var][l]) for l in labels]


def out_membership(score):
    """Fuzzify a 0..100 module output with the output sets."""
    return [trapezoid(score, OUT[l]) for l in LEVELS]


def centroid(strength_by_label, chunk=20000):
    """Clip each output set at its strength, aggregate by max, take the centroid."""
    n = len(next(iter(strength_by_label.values())))
    result = np.empty(n)
    shapes = {l: trapezoid(UNIVERSE, OUT[l]) for l in strength_by_label}
    for lo in range(0, n, chunk):
        hi = min(n, lo + chunk)
        agg = np.zeros((hi - lo, len(UNIVERSE)))
        for label, s in strength_by_label.items():
            agg = np.maximum(agg, np.minimum(s[lo:hi, None], shapes[label][None, :]))
        den = agg.sum(1)
        num = (agg * UNIVERSE).sum(1)
        result[lo:hi] = np.where(den > 0, num / np.maximum(den, 1e-12), NO_RULE_SCORE)
    return result


def run_module(inputs, rules):
    """Mamdani cycle for a grid module.

    inputs: list (one per variable) of lists of membership arrays (one per label)
    rules:  dict {(label_index, ...): output_label}
    Returns (crisp output, {combo: firing strength}).
    """
    n = len(inputs[0][0])
    fired = {o: [] for o in OUT}
    strengths = {}
    for combo, out in rules.items():
        w = np.minimum.reduce([inputs[k][i] for k, i in enumerate(combo)])
        strengths[combo] = w
        fired[out].append(w)
    agg = {o: (np.maximum.reduce(v) if v else np.zeros(n)) for o, v in fired.items()}
    return centroid(agg), strengths
