from ...interfaces.stemmer_interface import StemmerInterface
from farasa.stemmer import FarasaStemmer as Farasa

class FarasaStemmer(StemmerInterface):
    def __init__(self):
        pass

    def process(self, tokens_list: list) -> list:
        stemmer = Farasa()
        resulted_tokens_list = stemmer.stem(tokens_list)
        return resulted_tokens_list
