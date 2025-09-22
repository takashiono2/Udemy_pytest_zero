import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from tests.mock.translator import GoogleTraslator
import pytest

input_data = [
    ("私の名前は佐藤です","日本語","英語","My name is Sato"),
    ("こんにちは","日本語","英語","Hello"),
    ("おはよう","日本語","英語","good morning"),
]

@pytest.fixture(scope="module")
def trans():
    t = GoogleTraslator()
    print("create Translator")
    return t

# パラメータを渡したい parametrize を使う
@pytest.mark.parametrize("input_a, input_b, input_c, input_d", input_data)

def test_convert(input_a, input_b, input_c, input_d, trans):
    text_tanslated = trans.convert(input_a, input_b, input_c)
    assert text_tanslated == input_d
