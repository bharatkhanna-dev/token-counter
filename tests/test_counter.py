import unittest

from token_counter import count_tokens, count_tokens_by_model


class CountTokensTests(unittest.TestCase):
    def test_empty_text_has_zero_tokens(self):
        self.assertEqual(count_tokens(""), 0)

    def test_count_using_encoding_name(self):
        self.assertEqual(count_tokens("Hello, world!", "cl100k_base"), 4)

    def test_count_using_model_name(self):
        self.assertEqual(count_tokens_by_model("Hello, world!", "gpt-4"), 4)

    def test_non_string_input_is_rejected(self):
        with self.assertRaises(TypeError):
            count_tokens(123)  # type: ignore[arg-type]

    def test_unknown_encoding_is_rejected(self):
        with self.assertRaises(ValueError):
            count_tokens("hello", "not-a-real-model-or-encoding")


if __name__ == "__main__":
    unittest.main()
