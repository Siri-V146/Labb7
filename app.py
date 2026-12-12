import unittest

def hello():
    return "hello"

class TestApp(unittest.TestCase):
    def test_hello(self):
        self.assertEqual(hello(), "hello")

if __name__ == "__main__":
    print(hello())
#demonstrate webhook
