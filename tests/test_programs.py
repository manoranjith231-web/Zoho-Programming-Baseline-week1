"""Unit tests for the five Zoho Week 1 exercise functions."""

import os
import sys
import unittest

PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from importlib.util import spec_from_file_location, module_from_spec

def load_module(filename, name):
    path = os.path.join(PROJECT_ROOT, "src", filename)
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

even_odd = load_module("04_even_or_odd.py", "even_odd")
largest = load_module("05_largest_of_three.py", "largest")
sign = load_module("06_positive_negative_zero.py", "sign")
table = load_module("07_multiplication_table.py", "table")
summation = load_module("08_sum_of_natural_numbers.py", "summation")

class ExerciseTests(unittest.TestCase):
    def test_even_odd(self):
        self.assertEqual(even_odd.classify_even_odd(8), "Even")
        self.assertEqual(even_odd.classify_even_odd(-3), "Odd")
        self.assertEqual(even_odd.classify_even_odd(0), "Even")

    def test_largest(self):
        self.assertEqual(largest.largest_of_three(4, 9, 2), 9)
        self.assertEqual(largest.largest_of_three(5, 5, 1), 5)

    def test_sign(self):
        self.assertEqual(sign.classify_number(2), "Positive")
        self.assertEqual(sign.classify_number(-1), "Negative")
        self.assertEqual(sign.classify_number(0), "Zero")

    def test_table(self):
        self.assertEqual(table.multiplication_table(5, 3),
                         ["5 x 1 = 5", "5 x 2 = 10", "5 x 3 = 15"])

    def test_sum(self):
        self.assertEqual(summation.sum_natural_numbers(5), 15)
        self.assertEqual(summation.sum_natural_numbers(0), 0)
        with self.assertRaises(ValueError):
            summation.sum_natural_numbers(-1)

if __name__ == "__main__":
    unittest.main()
