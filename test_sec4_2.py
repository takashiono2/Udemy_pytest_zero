import pytest

@pytest.fixture()
def setup_processing():
    print("setup_processing")
    yield
    print("teardown_prosessing")

class TestExample():
    def test_hello(self, setup_processing):
        print("hello")

    def test_goodmorning(self):
        print("goodmoring")

    def test_goodafternoon(self, setup_processing):
        print("goodafternoon")

# @pytest.fixture()
# def setup_processing(request):
#     print("setup_processing")
#     def teardown_prosessing():
#         print("teardown_prosessing")
#     request.addfinalizer(teardown_prosessing)

# class TestExample():
#     def test_hello(self, setup_processing):
#         print("hello")

#     def test_goodmorning(self):
#         print("goodmoring")

#     def test_goodafternoon(self, setup_processing):
#         print("goodafternoon")

