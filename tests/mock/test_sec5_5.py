import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from tests.mock.translator import GoogleTraslator
import pytest

def test_convert():
    with pytest.raises(Exception):
        trans = GoogleTraslator()
        text_traslated = trans.convert("私の名前は佐藤です","日本語","ポルトガル語")
        print(text_traslated)