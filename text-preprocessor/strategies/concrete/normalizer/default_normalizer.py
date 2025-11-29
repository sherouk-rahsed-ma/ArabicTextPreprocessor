from ...interfaces.normalizer_interface import NormalizerInterface
import re

class DefaultNormalizer(NormalizerInterface):
    def __init__(
            self,
            formalize: bool = False,
            remove_non_arabic_characters: bool = False,
            remove_diacritics: bool = False,
            remove_numbers: bool = False,
            remove_non_ascii: bool = False,
            remove_punctuation: bool = False):
        self.resulted_tokens_list = []
        self.formalize = formalize
        self.remove_non_arabic_characters = remove_non_arabic_characters
        self.remove_diacritics = remove_diacritics
        self.remove_numbers = remove_numbers
        self.remove_non_ascii = remove_non_ascii
        self.remove_punctuation = remove_punctuation

    def process(self, tokens_list: list) -> list:
        self.resulted_tokens_list = tokens_list
        if self.formalize:
            self.resulted_tokens_list = self._formalize(self, self.resulted_tokens_list)
        if self.remove_non_arabic_characters:
            self.resulted_tokens_list = self._remove_non_arabic_characters(self, self.resulted_tokens_list)
        if self.remove_diacritics:
            self.resulted_tokens_list = self._remove_diacritics(self, self.resulted_tokens_list)
        if self.remove_numbers:
            self.resulted_tokens_list = self._remove_numbers(self, self.resulted_tokens_list)
        if self.remove_non_ascii:
            self.resulted_tokens_list = self._remove_non_asciis(self, self.resulted_tokens_list)
        if self.remove_punctuation:
            self.resulted_tokens_list = self._remove_punctuation(self, self.resulted_tokens_list)
        return self.resulted_tokens_list

    @staticmethod
    def _formalize(self, tokens_list: list) -> list:
        # Normalize the tokens that contain letters which in different values, return all those letters to it\'s original form
        for i, token in enumerate(tokens_list):
            token = re.sub('[إأآٱ]', 'ا', token)
            token = re.sub('[يئ]', 'ى', token)
            token = re.sub('ؤ', 'و', token)
            self.resulted_tokens_list[i] = token
        return self.resulted_tokens_list

    @staticmethod
    def _remove_non_arabic_characters(self, tokens_list: list) -> list:
        pattern = r'[^\u0600-\u06FF\s]'
        compiled_pattern = re.compile(pattern)
        for i, token in enumerate(tokens_list):
            if compiled_pattern.search(token):
                self.resulted_tokens_list.pop(i)
        return self.resulted_tokens_list

    @staticmethod
    def _remove_diacritics(self, tokens_list: list) -> list:
        pattern = r'[\\u064B-\\u0652]'
        compiled_pattern = re.compile(pattern)
        for i, token in enumerate(tokens_list):
            if compiled_pattern.search(token):
                self.resulted_tokens_list.pop(i)
        return self.resulted_tokens_list

    @staticmethod
    def _remove_numbers(self, tokens_list: list) -> list:
        # Normalize words that contain arabic/english numbers, remove all the arabic/english numbers
        pattern = r'\d|[\u0660-\u0669]'
        compiled_pattern = re.compile(pattern)
        for i, token in enumerate(tokens_list):
            if compiled_pattern.search(token):
                self.resulted_tokens_list.pop(i)
        return self.resulted_tokens_list

    @staticmethod
    def _remove_non_asciis(self, tokens_list: list) -> list:
        # Normalize words that contain non ascii chars, remove all the non ascii chars
        pattern = r'[^\x00-\x7F]+'
        compiled_pattern = re.compile(pattern)
        for i, token in enumerate(tokens_list):
            if compiled_pattern.search(token):
                self.resulted_tokens_list.pop(i)
        return self.resulted_tokens_list

    @staticmethod
    def _remove_punctuation(self, tokens_list: list) -> list:
        # Normalize words that contain arabic/english punctuation, remove all the arabic/english punctuation
        pattern = r'[.,!?;:\'"\"()\[\]{}/*\-؟،؛:\'""()«»]'
        compiled_pattern = re.compile(pattern)
        for i, token in enumerate(tokens_list):
            if compiled_pattern.search(token):
                self.resulted_tokens_list.pop(i)
        return self.resulted_tokens_list
