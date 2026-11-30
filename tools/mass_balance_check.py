import argparse
import numpy as np


def relative_drift(initial, final):
    initial = np.asarray(initial, dtype=float)
    final = np.asarray(final, dtype=float)
    return abs(final.sum() - initial.sum()) / max(abs(initial.sum()), 1e-12)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--initial", required=True)
    parser.add_argument("--final", required=True)
    parser.add_argument("--tolerance", type=float, default=1e-3)
    args = parser.parse_args()
    initial = np.load(args.initial)
    final = np.load(args.final)
    drift = relative_drift(initial, final)
    print(f"relative mass drift: {drift:.6f}")
    if drift > args.tolerance:
        raise SystemExit(f"FAIL: drift {drift:.6f} exceeds {args.tolerance}")
    print("PASS")


if __name__ == "__main__":
    main()
