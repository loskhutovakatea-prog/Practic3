"""Тесты разбора языка ассемблера."""

import unittest

from main import parse_program

SPEC_SOURCE = "load,723\nread,566\nwrite,960\nne,783\n"


class ParseTest(unittest.TestCase):
    """Проверка промежуточного представления."""

    def test_spec_fields(self):
        """Поля совпадают с тестами спецификации."""
        fields = [(c["a"], c["b"]) for c in parse_program(SPEC_SOURCE)]
        self.assertEqual(fields, [(17, 723), (28, 566), (14, 960), (10, 783)])

    def test_errors(self):
        """Неверные строки вызывают ошибку."""
        for text in ("jump,1", "load", "load,x", "load,-1", "load,8388608"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_program(text)


if __name__ == "__main__":
    unittest.main()
