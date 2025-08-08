from chatterbot.filters import BaseFilter

class CustomFilter(BaseFilter):
    def apply(self, statement):
        unwanted_words = ['spam', 'advertisement']
        for word in unwanted_words:
            if word in statement.text.lower():
                return "Sorry, I cannot provide that information."
        return statement.text
