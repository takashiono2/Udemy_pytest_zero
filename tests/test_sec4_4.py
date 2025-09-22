import pytest

@pytest.fixture(scope="module")
def setup_module():
    print("setup_module")
    yield
    print("teardown_module")

def test_hello_world(setup_module):
    print('Hello world');

def test_pytest(setup_module):
    print('pytest');

class TestExample():
    def test_hello_world(self, setup_module):
        print('Hello world');

    def test_pytest(self, setup_module):
        print('pytest');

# @pytest.fixture(scope="module")
# def setup_module(request):
#     print("setup_module")
#     def teardown_module():
#         print("teardown_module")
#     request.addfinalizer(teardown_module)

# def test_hello_world(setup_module):
#     print('Hello world');

# def test_pytest(setup_module):
#     print('pytest');

# class TestExample():
#     def test_hello_world(self, setup_module):
#         print('Hello world');

#     def test_pytest(self, setup_module):
#         print('pytest');
