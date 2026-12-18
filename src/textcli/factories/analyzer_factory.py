from textcli.analyzers.text_analyzer import TextAnalyzer

class AnalyzerFactory:
    @staticmethod
    def create(text):
        return TextAnalyzer(text)