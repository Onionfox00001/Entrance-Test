import unittest
from task1 import string_length_frequently

class TestMostFrequentLengthStrings(unittest.TestCase):

    def test_example_from_spec(self):
        self.assertEqual(
            string_length_frequently(["a", "ab", "abc", "cd", "def", "gh"]),
            ["ab", "cd", "gh"],
        )

    def test_all_same_length(self):
        self.assertEqual(
            string_length_frequently(["cat", "dog", "bat", "rat"]),
            ["cat", "dog", "bat", "rat"],
        )

    def test_single_string(self):
        self.assertEqual(
            string_length_frequently(["hello"]),
            ["hello"],
        )

    def test_empty_array(self):
        self.assertEqual(string_length_frequently([]), [])

    def test_tie_between_two_lengths(self):
        # lengths 1 and 2 both appear twice — all strings returned
        self.assertEqual(
            string_length_frequently(["a", "bb", "c", "dd"]),
            ["a", "bb", "c", "dd"],
        )

    def test_mixed_lengths_with_clear_winner(self):
        self.assertEqual(
            string_length_frequently(["x", "ab", "cd", "ef", "longer"]),
            ["ab", "cd", "ef"],
        )

    def test_all_different_lengths(self):
        # all lengths appear once — all strings returned
        self.assertEqual(
            string_length_frequently(["a", "bb", "ccc", "dddd"]),
            ["a", "bb", "ccc", "dddd"],
        )


if __name__ == "__main__":
    unittest.main()
