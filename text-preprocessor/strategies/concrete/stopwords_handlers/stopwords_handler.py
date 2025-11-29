from ...interfaces.stopwords_handler_interface import StopwordsHandlerInterface
import re

class StopwordsHandler(StopwordsHandlerInterface):
    def __init__(self, remove_stopwords: bool = False):
        self.resulted_tokens_list = []
        self.stopwords_list = self._load_stopwords()
        self.remove_stopwords = remove_stopwords


    def process(self, tokens_list: list) -> list:
        if self.remove_stopwords:
            self.resulted_tokens_list = self._remove_stopwords(self, tokens_list)
        return self.resulted_tokens_list

    @staticmethod
    def _remove_stopwords(self, tokens_list: list) -> list:
        for token in tokens_list:
            if token not in self.stopwords_list and not token.isspace():
                self.resulted_tokens_list.append(token)
        return self.resulted_tokens_list

    @staticmethod
    def _load_stopwords():
        return [
            'في', 'من', 'الى', 'على', 'أن', 'ما', 'هذا', 'هذه', 'كان', 'يكون',
            'مع', 'هو', 'هي', 'هم', 'كنت', 'عن', 'لا', 'لم', 'ليس', 'وليس',
            'بين', 'ذلك', 'كذلك', 'أيضا', 'كما', 'أو', 'لكن', 'ثم', 'إذا',
            'كل', 'قد', 'حيث', 'هناك', 'كانت', 'لقد', 'إن', 'إذ', 'مثل', 'أي',
            'بعض', 'قال', 'بعد', 'قبل', 'عند', 'فوق', 'تحت', 'خلال', 'أمام',
            'وراء', 'ضد', 'منذ', 'حتى', 'إلا', 'غير', 'لك', 'له', 'لها', 'لهم',
            'أنت', 'أنتم', 'أنتن', 'أنا', 'نحن', 'هن', 'أن', 'إن', 'صار',
            'ظل', 'أصبح', 'أمسى', 'بات', 'الذي', 'التي', 'الذين', 'اللاتي',
            'أيها', 'أيتها', 'هؤلاء', 'تلك', 'هذان', 'هاتان', 'الذان', 'اللتان'
        ]