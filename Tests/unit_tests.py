import unittest
from ListFunc import list_functions

class ListFunctTests(unittest.TestCase):
    def test_listfunct(self):
        return_value = ['U __cxa_finalize', 'T hello', 'U puts']
        self.assertListEqual(list_functions("Tests/mylib.so"),return_value)

if __name__ == '__main__':
    unittest.main()