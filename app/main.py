from tabulate import tabulate

from app.cli import parse_args
from app.csv_reader import read_csv_files
from app.reports.registry import REPORTS


def main():
    args = parse_args()

    if args.report not in REPORTS:
        print(f"Unknown report: {args.report}")
        print(f"Available reports: {', '.join(REPORTS.keys())}")
        return

    try:
        videos = read_csv_files(args.files)
    except FileNotFoundError as e:
        print(e)
        return
    except ValueError as e:
        print(e)
        return

    report = REPORTS[args.report]()
    result = report.generate(videos)

    table = [
        [video.title, video.ctr, video.retention_rate]
        for video in result
    ]

    print(
        tabulate(
            table,
            headers=["title", "ctr", "retention_rate"],
            tablefmt="grid"
        )
    )


if __name__ == "__main__":
    main()