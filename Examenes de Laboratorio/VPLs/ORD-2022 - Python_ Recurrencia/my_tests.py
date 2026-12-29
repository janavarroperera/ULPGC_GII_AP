import unittest

from test_utils  import *
from solve       import *

class My_Tests(unittest.TestCase):
    def test_from_data_to_item(self):
        content = """3 4 1
                  """
        p, q, _ = from_data_to_items(content)
        self.assertEqual(3, p)
        self.assertEqual(4, q)
        return

    def test_1(self):
        content = """3 3 1
                  """
        p, q, _ = from_data_to_items(content)
        result  = solve(p, q)

        self.assertEqual(1, result)
        return
