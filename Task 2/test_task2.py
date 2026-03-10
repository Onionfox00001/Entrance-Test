import unittest
from task2 import sum_of_two_integers

class TestSumTopTwo(unittest.TestCase):

    def test_example_from_spec(self):
        self.assertEqual(sum_of_two_integers([1, 4, 2, 3, 5]), 9)

    def test_negative_numbers(self):
        self.assertEqual(sum_of_two_integers([-5, -1, -3, -2]), -3)

    def test_duplicates_at_the_top(self):
        self.assertEqual(sum_of_two_integers([3, 3, 1, 2]), 6)

    def test_two_elements_only(self):
        self.assertEqual(sum_of_two_integers([7, 8]), 15)

    def test_all_same_values(self):
        self.assertEqual(sum_of_two_integers([4, 4, 4, 4]), 8)

    def test_large_numbers(self):
        self.assertEqual(sum_of_two_integers([1000000, 999999, 1, 2]), 1999999)

    def test_mix_of_negative_and_positive(self):
        self.assertEqual(sum_of_two_integers([-10, 0, 5, -3, 2]), 7)

    def test_raises_on_empty_array(self):
        with self.assertRaises(ValueError):
            sum_of_two_integers([])

    def test_raises_on_single_element(self):
        with self.assertRaises(ValueError):
            sum_of_two_integers([42])


if __name__ == "__main__":
    unittest.main()
