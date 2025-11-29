from abc import ABC, abstractmethod

class StemmerInterface(ABC):
    @abstractmethod
    def process(self, tokens_list: list) -> list:
        pass