import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from tests.mock.translator import GoogleTraslator
import pytest

def test_mock_exception(mocker):
    mock_obj = mocker.patch("tests.mock.translator.GoogleTraslator.get_language_id")
    mock_obj.side_effect = Exception("ConvetException")

    with pytest.raises(Exception) as e:
        trans = GoogleTraslator()
        text_traslated = trans.convert("私の名前は佐藤です","日本語","英語")
        print(text_traslated)

    print(e.value)
    print(e.value.args[0])

