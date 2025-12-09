"""
"""
import argparse
from pathlib import Path

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def main(filename: Path):
    print(filename)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
