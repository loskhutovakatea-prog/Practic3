"""Тесты интерпретатора."""

import unittest

from main import parse_program
from encoder import encode_program
from interpreter import Machine


def run_file(path):
    """Ассемблировать и выполнить программу из файла."""
    with open(path, encoding="utf-8") as file:
        code = encode_program(parse_program(file.read()))
    machine = Machine()
    machine.run(code)
    return machine


def cells(machine, start, count):
    """Получить значения count ячеек начиная с адреса start."""
    return [machine.memory.get(start + i, 0) for i in range(count)]


class InterpreterTest(unittest.TestCase):
    """Проверка выполнения программ."""

    def test_copy_array(self):
        """Массив копируется на новое место."""
        machine = run_file("examples/copy_array.csv")
        self.assertEqual(cells(machine, 200, 5), [11, 22, 33, 44, 55])

    def test_not_equal(self):
        """Разные значения дают 1, равные дают 0."""
        machine = run_file("examples/ne_demo.csv")
        self.assertEqual(cells(machine, 20, 2), [1, 0])

    def test_vector_programs(self):
        """Результат записан в исходный вектор."""
        cases = {
            "task": (100, [0, 1, 0, 1, 1, 1, 0]),
            "example1": (300, [0, 0, 0, 0, 0, 0, 0]),
            "example2": (400, [1, 1, 1, 1, 1, 1, 1]),
            "example3": (500, [1, 0, 1, 1, 0, 1, 0]),
        }
        for name, (start, expected) in cases.items():
            with self.subTest(name=name):
                machine = run_file(f"examples/{name}.csv")
                self.assertEqual(cells(machine, start, 7), expected)

    def test_truncated_code(self):
        """Обрезанная команда вызывает ошибку."""
        with self.assertRaises(ValueError):
            Machine().run(bytes([0x71, 0x5A]))


if __name__ == "__main__":
    unittest.main()
