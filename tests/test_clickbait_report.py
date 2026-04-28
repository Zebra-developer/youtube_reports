from app.models import VideoMetric
from app.reports.clickbait import ClickbaitReport


def test_clickbait_report_filters_correctly():
    videos = [
        VideoMetric("A", 20, 30, 1, 1, 1),
        VideoMetric("B", 10, 20, 1, 1, 1),
        VideoMetric("C", 25, 50, 1, 1, 1),
    ]

    report = ClickbaitReport()

    result = report.generate(videos)

    assert len(result) == 1
    assert result[0].title == "A"


def test_clickbait_report_sorted_by_ctr():
    videos = [
        VideoMetric("A", 20, 30, 1, 1, 1),
        VideoMetric("B", 30, 20, 1, 1, 1),
    ]

    report = ClickbaitReport()
    result = report.generate(videos)

    assert result[0].title == "B"
    assert result[1].title == "A"