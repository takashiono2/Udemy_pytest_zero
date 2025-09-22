from deep_translator import GoogleTranslator

class GoogleTraslator():
    def __init__(self):
        self.translator = GoogleTranslator()

    def get_language_id(self, language_name):
          languages = {
            '日本語': 'ja',
            '英語': 'en',
            '中国語': 'zh',
            'フランス語': 'fr',
            'ドイツ語': 'de',
            'イタリア語': 'it',
            '韓国語': 'ko',
            'ロシア語': 'ru',
            'スペイン語': 'es'
          }
          return languages[language_name]

    def convert(self, text_original, language_original_name, language_translated_name):
        # pass
        language_original_id = self.get_language_id(language_original_name)
        language_translated_id = self.get_language_id(language_translated_name)
        translator = GoogleTranslator(source=language_original_id, target=language_translated_id)
        text_translated = translator.translate(text_original)
        return text_translated