def setup_module(module):
    print("setup_module")

def teardown_module(module):
    print("teardown_module")

def test_hello_world():
    print("test_hello_world")

def test_pytest():
    print("pytest")

class TestExample():
    def test_hello_world(self):
        print('test_hello_world')

    def test_pytest(self):
        print('pytest')