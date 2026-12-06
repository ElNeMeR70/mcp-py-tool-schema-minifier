import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertNotIn('$comment', core.minify_schema({'type':'string','$comment':'x'}))

if __name__ == "__main__":
    unittest.main()
