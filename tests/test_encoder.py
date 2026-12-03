"""Тесты формирования машинного кода."""

import unittest

from main import parse_program
from encoder import encode_program


class EncodeTest(unittest.TestCase):
    """Байты совпадают с тестами спецификации."""

    def test_spec_bytes(self):
        """Каждая команда кодируется как в спецификации."""
        cases = {
            "load,723": [0x71, 0x5A, 0x00, 0x00],
            "read,566": [0xDC, 0x46, 0x00, 0x00, 0x00],
            "write,960": [0x0E, 0x78, 0x00, 0x00, 0x00],
            "ne,783": [0xEA, 0x61, 0x00, 0x00, 0x00],
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                data = encode_program(parse_program(source))
                self.assertEqual(data, bytes(expected))


if __name__ == "__main__":
    unittest.main()
