from ...interfaces.stemmer_interface import StemmerInterface
import re

class LightStemmer(StemmerInterface):
    def __init__(self):
        self.resulted_tokens_list = []

    # LIGHT
    # STEMMING - PREFIXES:
    # ["ال", "ب", "ك", "ل", "و", "س", "سوف", "ف", "أ"]
    #
    # LIGHT
    # STEMMING - SUFFIXES:
    # ["ي", "ك", "كِ", "ه", "ها", "نا", "كم", "كن", "هم", "هن", "ون", "ين", "ات", "ان", "تين", "تان", "ة"]
    def process(self, tokens_list: list) -> list:
        self.resulted_tokens_list = self._stem_prefix_patter(self, tokens_list)
        self.resulted_tokens_list = self._stem_suffix_patter(self, self.resulted_tokens_list)
        return self.resulted_tokens_list

    @staticmethod
    def _stem_prefix_patter(self, tokens_list: list) -> list:
        prefix_pattern = r'^(ال|ب|ك|ل|و|س|سوف|ف|أ)'
        prefix_compiled_pattern = re.compile(prefix_pattern)
        for token in tokens_list:
            if not prefix_compiled_pattern.search(token):
                self.resulted_tokens_list.append(token)
        return self.resulted_tokens_list

    @staticmethod
    def _stem_suffix_patter(self, tokens_list: list) -> list:
        suffix_pattern = r'(ي|ك|كِ|ه|ها|نا|كم|كن|هم|هن|ون|ين|ات|ان|تين|تان|ة)$'
        suffix_compiled_pattern = re.compile(suffix_pattern)
        for token in tokens_list:
            if not suffix_compiled_pattern.search(token):
                self.resulted_tokens_list.append(token)
        return self.resulted_tokens_list
