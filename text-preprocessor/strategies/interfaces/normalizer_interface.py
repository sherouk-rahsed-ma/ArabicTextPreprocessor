from abc import ABC, abstractmethod

class NormalizerInterface(ABC):
    @abstractmethod
    def process(self, tokens_list: list) -> list:
        pass