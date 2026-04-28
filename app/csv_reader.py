import csv
from pathlib import Path

from app.models import VideoMetric


EXPECTED_COLUMNS = {
    "title",
    "ctr",
    "retention_rate",
    "views",
    "likes",
    "avg_watch_time",
}


def parse_rows(file) -> list[VideoMetric]:
    sample = file.read(1024)
    file.seek(0)

    # Проверяем разделитель вручную
    delimiter = "," if "," in sample else ";"

    reader = csv.DictReader(file, delimiter=delimiter)

    if not reader.fieldnames:
        raise ValueError("CSV file has no headers")

    normalized_headers = {header.strip() for header in reader.fieldnames}

    if normalized_headers != EXPECTED_COLUMNS:
        raise ValueError(
            f"Invalid CSV headers. Got: {reader.fieldnames}"
        )

    videos = []

    for row in reader:
        videos.append(
            VideoMetric(
                title=row["title"].strip(),
                ctr=float(row["ctr"]),
                retention_rate=float(row["retention_rate"]),
                views=int(row["views"]),
                likes=int(row["likes"]),
                avg_watch_time=float(row["avg_watch_time"]),
            )
        )

    return videos


#===========================================
#============ОСНОВНАЯ ФУНКЦИЯ===============
#===========================================
'''
Что делает:
- проверка существования файлов
- поддержка разных кодировок
- парсинг CSV через DictReader
- преобразование в VideoMetric
'''
def read_csv_files(file_paths: list[str]) -> list[VideoMetric]:
    videos = []

    for file_path in file_paths:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        file_loaded = False

        for encoding in ("utf-8-sig", "utf-8", "cp1251"):
            try:
                with open(
                    path,
                    newline="",
                    encoding=encoding
                ) as file:
                    videos.extend(parse_rows(file))
                    file_loaded = True
                    break

            except UnicodeDecodeError:
                continue

        if not file_loaded:
            raise ValueError(
                f"Could not read file: {file_path}"
            )

    return videos