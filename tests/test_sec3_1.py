import pytest

@pytest.fixture
def setup_and_teardown():
    print("\nフィクスチャのセットアップ中...")
    yield
    print("\nフィクスチャのクリーンアップ中...")

# テスト関数の引数にフィクスチャ名を指定して使用します。
def test_hello_world(setup_and_teardown):
    print("hello_world")

def test_pytest(setup_and_teardown):
    print("pytest")


# def setup_function(function):
#     print()
#     print("setup_function")

# def teardown_function(function):
#     print()
#     print("teardown_function")

# def test_hello_world():
#     print()
#     print("hello_world")

# def test_pytest():
#     print()
#     print("pytest")