import importlib.util
from pathlib import Path
import unittest

EXAMPLES = Path(__file__).resolve().parents[1] / 'examples' / 'lesson01'

def load(name):
    spec = importlib.util.spec_from_file_location(name, EXAMPLES / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class LessonOneRules(unittest.TestCase):
    def test_line_total(self):
        m = load('stage5_functions')
        self.assertEqual(m.line_total(200, 12), 2400)
        self.assertEqual(m.line_total(0, 7), 0)

    def test_discount_below_boundary_and_above(self):
        m = load('stage5_functions')
        self.assertEqual(m.apply_discount(4999), (4999, 0))
        self.assertEqual(m.apply_discount(5000), (4500, 500))
        self.assertEqual(m.apply_discount(6000), (5400, 600))

    def test_complete_program_rules(self):
        m = load('stage6_complete_shop')
        self.assertEqual(m.line_total(500, 12), 6000)
        self.assertEqual(m.apply_discount(6000), (5400, 600))
        self.assertEqual(m.apply_discount(4000), (4000, 0))

if __name__ == '__main__':
    unittest.main()
