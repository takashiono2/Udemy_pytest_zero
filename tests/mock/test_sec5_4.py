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
    def param_select(param):
        if param == "日本語":
            return "ja"
        else:
            return "fr"
    mock_obj = mocker.patch("tests.mock.translator.GoogleTraslator.get_language_id")
    mock_obj.side_effect = param_select

    text_tanslated = trans.convert("私の名前は佐藤です。","日本語","英語")
    print(text_tanslated)

    mock_args = mock_obj.call_args_list
    print(mock_args)
    # assert mock_args[0][0][0] == '日本語'
    # asset mock_args[1][0][0] == '英語'