from .interfaces.lemmatizer_interface import LemmatizerInterface
from .interfaces.normalizer_interface import NormalizerInterface
from .interfaces.stemmer_interface import StemmerInterface
from .interfaces.stopwords_handler_interface import StopwordsHandlerInterface
from .concrete.normalizer.default_normalizer import DefaultNormalizer

class Preprocessor:
    def __init__(self,
                 lemmatizer: LemmatizerInterface = None,
                 stemmer: StemmerInterface = None,
                 stopwords_handler: StopwordsHandlerInterface = None):
        self.text = ""
        self.lemmatizer = lemmatizer
        self.normalizer = DefaultNormalizer()
        self.stemmer = stemmer
        self.stopwords_handler = stopwords_handler

    def execute(self, raw_text: str) -> list:
        self.text = [token.strip() for token in raw_text.split()]
        self.text = self.normalizer.process(self.text)
        if self.stopwords_handler is not None:
            self.text = self.stopwords_handler.process(self.text)
        if self.stemmer is not None:
            self.text = self.stemmer.process(self.text)
        if self.lemmatizer is not None:
            self.text = self.lemmatizer.process(self.text)
        return self.text

