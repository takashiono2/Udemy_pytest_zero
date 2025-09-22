import pytest

@pytest.fixture(scope="class")
def setup_processing():
    print("setup_processing")
    yield
    print("teardown_processing")

class TestExample():
    def test_example1(self, setup_processing):
        print('Hello world');

    def test_example2(self, setup_processing):
        print('pytest');

# @pytest.fixture(scope="class")
# def setup_processing(request):
#     print("setup_processing")
#     def teardown_processing():
#         print("teardown_processing")
#     request.addfinalizer(teardown_processing)

# class TestExample():
#     def test_example1(self, setup_processing):
#         print('Hello world');

#     def test_example2(self, setup_processing):
#         print('pytest');


