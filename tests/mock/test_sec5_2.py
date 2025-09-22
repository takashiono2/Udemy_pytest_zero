import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from tests.mock.translator import GoogleTraslator
import pytest

@pytest.fixture(scope="module")
def trans():
    t = GoogleTraslator()
    print("create Translator")
    return t

def test_japanese_to_english(trans, mocker):
    mocker.patch("tests.mock.translator.GoogleTraslator.convert", return_value="hello world")
    text_tanslated = trans.convert("私の名前は佐藤です。","日本語","英語")
    print(text_tanslated)
    # assert text_tanslated == "My name is Sato."

def test_english_to_japanese(trans, mocker):
    mocker.patch("tests.mock.translator.GoogleTraslator.get_language_id", return_value="ja")
    text_tanslated = trans.convert("私の名前は佐藤です。","日本語","英語")
    print(text_tanslated)
    # assert text_tanslated == "私の名前は佐藤です。"