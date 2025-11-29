from abc import ABC, abstractmethod

class LemmatizerInterface(ABC):
    @abstractmethod
    def process(self, tokens_list: list) -> list:
        pass