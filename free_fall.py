"""Vertical free-fall simulator; air resistance is neglected.

Height is measured upward from ground. Positive velocity is upward,
so the constant gravitational acceleration is -g.
"""
import argparse
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def impact_time(h0: float, v0: float, g: float) -> float:
    """Return the non-negative time when the object reaches ground level."""
    if h0 < 0:
        raise ValueError("Initial height must be >= 0.")
    if g <= 0:
        raise ValueError("Gravity must be > 0.")
    if h0 == 0 and v0 <= 0:
        return 0.0
    discriminant = v0**2 + 2 * g * h0
    t = (v0 + np.sqrt(discriminant)) / g
    if t < 0:
        raise ValueError("The object does not reach the ground in forward time.")
    return float(t)


def simulate(h0=15.0, v0=0.0, g=9.81, points=300):
    """Return arrays for time, height, velocity and acceleration until impact."""
    if h0 < 0 or g <= 0 or points < 2:
        raise ValueError("Use h0 >= 0, g > 0 and points >= 2.")
    tf = impact_time(h0, v0, g)
    t = np.linspace(0, tf, points)
    height = np.maximum(h0 + v0*t - 0.5*g*t**2, 0)
    velocity = v0 - g*t
    acceleration = np.full_like(t, -g)
    return t, height, velocity, acceleration


def main():
    parser = argparse.ArgumentParser(description="Simulate vertical free fall.")
    parser.add_argument("--height", type=float, default=15.0, help="initial height (m)")
    parser.add_argument("--velocity", type=float, default=0.0,
                        help="initial velocity (m/s); upward is positive")
    parser.add_argument("--gravity", type=float, default=9.81, help="gravity (m/s^2)")
    parser.add_argument("--output", default="free_fall_graph.png", help="graph filename")
    args = parser.parse_args()

    t, h, v, a = simulate(args.height, args.velocity, args.gravity)
    print("\nFREE-FALL SIMULATION")
    print("--------------------")
    print(f"Initial height       : {args.height:.3f} m")
    print(f"Initial velocity     : {args.velocity:.3f} m/s")
    print(f"Gravity              : {args.gravity:.3f} m/s^2")
    print(f"Time to reach ground : {t[-1]:.3f} s")
    print(f"Impact velocity      : {v[-1]:.3f} m/s")
    print(f"Impact speed         : {abs(v[-1]):.3f} m/s")

    fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)
    axes[0].plot(t, h)
    axes[0].set_ylabel("Height (m)")
    axes[0].set_title("Vertical free fall (air resistance neglected)")
    axes[1].plot(t, v)
    axes[1].set_ylabel("Velocity (m/s)")
    axes[2].plot(t, a)
    axes[2].set_ylabel("Acceleration (m/s²)")
    axes[2].set_xlabel("Time (s)")
    for ax in axes:
        ax.grid(True, alpha=0.3)
        ax.axhline(0, linewidth=0.8)
    fig.tight_layout()
    output = Path(args.output)
    fig.savefig(output, dpi=160)
    print(f"Graph saved to        : {output.resolve()}")
    plt.show()


if __name__ == "__main__":
    main()
