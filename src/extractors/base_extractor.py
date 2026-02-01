from abc import ABC, abstractmethod

class BaseExtractor(ABC):
    @abstractmethod
    def extract_details(self, text: str, common: dict) -> dict:
        pass
