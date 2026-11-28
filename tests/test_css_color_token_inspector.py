import unittest
from css_color_token_inspector import inspect

class ColorTokenTests(unittest.TestCase):
    def test_hex_and_functions(self):
        result = inspect("a { color: #abc; background: rgb(1, 2, 3); border: hsl(2 3% 4%); }")
        self.assertEqual(result["tokenCount"], 3)
        self.assertEqual([item["kind"] for item in result["occurrences"]], ["hex", "rgb", "hsl"])
    def test_ignores_comments_and_strings(self):
        result = inspect('/* #abc */ a::after { content: "#fff"; color:#000; }')
        self.assertEqual(result["tokenCount"], 1)
        self.assertEqual(result["occurrences"][0]["token"], "#000")
    def test_counts_repeated_tokens(self):
        result = inspect("a{c:#abc} b{c:#abc}")
        self.assertEqual(result["counts"]["#abc"], 2)
    def test_positions(self):
        self.assertEqual(inspect("a{}\n x{color:#123}")["occurrences"][0]["line"], 2)
    def test_no_colors(self):
        self.assertEqual(inspect("a { margin: 0; }")["tokenCount"], 0)

if __name__ == "__main__": unittest.main()
