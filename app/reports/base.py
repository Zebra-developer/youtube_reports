from abc import ABC, abstractmethod
from app.models import VideoMetric


# абстрактный класс отчета 
# делает все отчёты с одинаковым интерфейсом
class BaseReport(ABC):

    @abstractmethod
    def generate(self, videos: list[VideoMetric]):
        pass