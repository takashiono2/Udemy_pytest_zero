import pytest

class TestExample():
    @pytest.fixture
    def setup_and_teardown(self):
        print("\nフィクスチャのセットアップ中...")
        yield
        print("\nフィクスチャのクリーンアップ中...")

    def test_example1(self, setup_and_teardown):
        print("hello world")

    def test_example2(self, setup_and_teardown):
        print("pytest!")


# class TestExample():
#     def setup_method(self,method):
#         print("setup_method")

#     def teardown_method(self,method):
#         print("teardown_method")

#     def test_example1(self):
#         print("hello world")

#     def test_example2(self):
#         print("pytest!")