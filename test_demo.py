import unittest
from demo import run

class DemoTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual(run('approved')['decision'], 'ALLOW')
        self.assertEqual(run('unsafe')['decision'], 'BLOCK')
        self.assertEqual(len(run('unsafe')['reasons']), 3)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run("unknown")

if __name__ == "__main__": unittest.main()
