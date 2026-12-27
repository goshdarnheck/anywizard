import unittest
from unittest.mock import patch

from Text import TextGenerator


class TextGeneratorTest(unittest.TestCase):
    def test_noun_capitalization(self):
        for line, expected in [
            ("hallowe'en", "Hallowe'en"),
            ("WIZARD’S HAT", "Wizard’s Hat"),
            ("rock'n'roll", "Rock'n'roll"),
            ("'moon' light-blue", "'Moon' Light-Blue"),
        ]:
            with self.subTest(line=line), patch('Text.random.choice', return_value=line + '\n'):
                self.assertEqual(TextGenerator().getNoun(), expected)
