import pytest

@pytest.fixture()
def setup_processing(request):
    print("setup_processing")
    def teardown_prosessing():
        print("teardown_prosessing")
    request.addfinalizer(teardown_prosessing)

def test_hello(setup_processing):
    print("hello")

def test_goodmorning():
    print("goodmoring")

def test_goodafternoon(setup_processing):
    print("goodafternoon")

