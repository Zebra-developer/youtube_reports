from app.models import VideoMetric
from app.reports.base import BaseReport


# бизнес логика отчета и сортировка
class ClickbaitReport(BaseReport):

    def generate(self, videos: list[VideoMetric]) -> list[VideoMetric]:
        filtered = [
            video
            for video in videos
            if video.ctr > 15 and video.retention_rate < 40
        ]

        return sorted(
            filtered,
            key=lambda video: video.ctr,
            reverse=True
        )