"""Replay archived manuscript results with optional full computations."""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from shutil import copytree

import pandas as pd

root = Path(__file__).resolve().parent / "research"

def run(script, *args, directory=root):
    subprocess.run([sys.executable, script, *args], cwd=directory, check=True)

def compare(path, expected):
    pd.testing.assert_frame_equal(pd.read_csv(path), pd.read_csv(expected), check_dtype=False)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--benchmark", action="store_true")
    p.add_argument("--rank", action="store_true")
    args = p.parse_args()
    run("check.py")
    rank = pd.read_csv(root / "rank27.csv")
    assert len(rank) == 35 and (rank.predicted == rank.observed).all()
    run("report27.py")
    if args.benchmark or args.rank:
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "research"
            copytree(root, work)
            if args.benchmark:
                run("codec27.py", "fresh", directory=work)
                compare(work / "fresh27.csv", root / "fresh27.csv")
            if args.rank:
                for script, csv in [("rank27.py", "rank27.csv"), ("counts.py", "counts.csv")]:
                    run(script, directory=work)
                    compare(work / csv, root / csv)
    print("Requested checks passed.")

if __name__ == "__main__":
    main()
