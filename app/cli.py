import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate YouTube reports"
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="List of CSV files"
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Report name"
    )

    return parser.parse_args()