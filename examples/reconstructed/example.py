"""Reconstructed deterministic baseline, not a trained model."""
import math
def select_port(scores):
    scores = tuple(scores)
    if not scores or any(not math.isfinite(v) for v in scores):
        raise ValueError("Provide finite comparable scores for at least one port")
    # First maximum wins ties. Larger scores are assumed better.
    return max(range(len(scores)), key=scores.__getitem__)
