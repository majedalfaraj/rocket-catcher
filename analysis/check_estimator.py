"""Independent synthetic check of Rocket Catcher's v5 estimator.

Usage: python check_estimator.py /path/to/eecs106a-proj

Requires NumPy. Imports the real tracker from the supplied checkout.
This experiment has known synthetic ground truth and does not use robot data,
simulate contact, or measure catch success.
"""

import argparse
import math
from pathlib import Path
import sys

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="Path to eecs106a-proj checkout")
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo.resolve() / "src" / "rocket_catcher"))
    from rocket_catcher.kf_tracker import GraspTracker, TrackerParams

    line_length = 0.84
    omega = math.sqrt(9.81 / line_length)
    sample_times = np.arange(0.0, 8.0, 1.0 / 30.0)
    horizons = (0.15, 0.30, 0.50)
    rng = np.random.default_rng(5)

    def ground_truth(t):
        return np.array([
            0.10 + 0.08 * np.sin(omega * t),
            0.55 + 0.024 * np.cos(omega * t),
            0.40,
        ])

    measurements = np.array([ground_truth(t) for t in sample_times])
    measurements += rng.normal(0.0, 0.015, measurements.shape)

    print("Synthetic small-angle swing, fixed pivot, 30 Hz, 1.5 cm measurement noise per axis.")
    print("Discard first 1 s; compare XY error to exact future position.")
    print("Overlapping prediction windows are correlated, not independent trials.")
    print("Model        Horizon  Samples  Median (cm)  95th percentile (cm)")
    for model in ("pendulum", "cv"):
        tracker = GraspTracker(TrackerParams(motion_model=model))
        errors = {h: [] for h in horizons}
        for t, measurement in zip(sample_times, measurements):
            tracker.add_wrist(t, measurement)
            if t < 1.0:
                continue
            for horizon in horizons:
                estimate = tracker.state(t + horizon)
                error = estimate.p[:2] - ground_truth(t + horizon)[:2]
                errors[horizon].append(100.0 * np.linalg.norm(error))

        for horizon, values in errors.items():
            print(f"{model:12s} {horizon:7.2f}  {len(values):7d}  "
                  f"{np.median(values):11.2f}  {np.percentile(values, 95):20.2f}")
        print(f"  Mean NIS (last 50 accepted measurements): {tracker.mean_nis('wrist'):.2f}; "
              f"filter restarts: {tracker.restarts}")


if __name__ == "__main__":
    main()
