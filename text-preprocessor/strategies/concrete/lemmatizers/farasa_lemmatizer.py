from ...interfaces.lemmatizer_interface import LemmatizerInterface
from farasa.lemmatizer import FarasaLemmatizer as Farasa

class FarasaLemmatizer(LemmatizerInterface):

    def process(self, tokens_list: list) -> list:
        lemmatizer = Farasa()
        resulted_tokens_list = lemmatizer.lemmatize(tokens_list)
        return  resulted_tokens_list
