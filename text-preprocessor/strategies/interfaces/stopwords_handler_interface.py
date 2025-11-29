from abc import ABC, abstractmethod

class StopwordsHandlerInterface(ABC):
    @abstractmethod
    def process(self, tokens_list: list) -> list:
        pass