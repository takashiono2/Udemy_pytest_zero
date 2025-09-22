import pytest

# @pytest.fixture(scope="module")
# def setup_module():
#     print("setup_module")
#     yield
#     print("teardown_module")

# def test_hello_world(setup_module):
#     print('Hello world');

# def test_pytest(setup_module):
#     print('pytest');

# class TestExample():
#     def test_hello_world(self, setup_module):
#         print('Hello world');

#     def test_pytest(self, setup_module):
#         print('pytest');

@pytest.fixture(autouse=True)
def setup_processing(request):
    print("setup_processing")
    def teardown_processing():
        print("teardown_processing")
    request.addfinalizer(teardown_processing)

class TestExample():
    def test_hello(self):
        print("hello")

    def test_goodmorning(self):
        print("goodmoring")

    def test_goodafternoon(self):
        print("goodafternoon")