"""Интерпретатор УВМ с раздельной памятью команд и данных."""

import argparse
import csv
import os
import sys

from spec import OPCODE_BITS, OPCODES, OPERAND_BITS, SIZES

NAMES = {code: name for name, code in OPCODES.items()}
OPCODE_MASK = (1 << OPCODE_BITS) - 1


class Machine:
    """Состояние УВМ: аккумулятор и память данных."""

    def __init__(self):
        """Создать машину с нулевыми аккумулятором и памятью."""
        self.accumulator = 0
        self.memory = {}

    def load(self, operand):
        """Загрузить константу в аккумулятор."""
        self.accumulator = operand

    def read(self, operand):
        """Прочитать значение из памяти в аккумулятор."""
        self.accumulator = self.memory.get(operand, 0)

    def write(self, operand):
        """Записать аккумулятор в память."""
        self.memory[operand] = self.accumulator

    def not_equal(self, operand):
        """Сравнить аккумулятор с ячейкой памяти: 1 если не равны."""
        value = self.memory.get(operand, 0)
        self.accumulator = int(self.accumulator != value)

    def execute(self, command):
        """Выполнить одну декодированную команду."""
        handlers = {
            "load": self.load,
            "read": self.read,
            "write": self.write,
            "ne": self.not_equal,
        }
        handlers[command["op"]](command["b"])

    def run(self, code):
        """Основной цикл: выборка, декодирование, выполнение."""
        position = 0
        while position < len(code):
            command = decode_command(code, position)
            self.execute(command)
            position += SIZES[command["op"]]


def decode_command(code, position):
    """Декодировать команду, начинающуюся с байта position."""
    opcode = code[position] & OPCODE_MASK
    if opcode not in NAMES:
        raise ValueError(f"неизвестный код {opcode}, байт {position}")
    name = NAMES[opcode]
    chunk = code[position:position + SIZES[name]]
    if len(chunk) < SIZES[name]:
        raise ValueError(f"обрезанная команда, байт {position}")
    word = int.from_bytes(chunk, "little")
    operand = (word >> OPCODE_BITS) & ((1 << OPERAND_BITS[name]) - 1)
    return {"op": name, "a": opcode, "b": operand}


def write_dump(path, memory, start, end):
    """Сохранить ячейки с адресами от start до end включительно в CSV."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["address", "value"])
        for address in range(start, end + 1):
            writer.writerow([address, memory.get(address, 0)])


def parse_args(argv):
    """Разобрать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("binary", help="файл с машинным кодом")
    parser.add_argument("dump", help="файл дампа памяти CSV")
    parser.add_argument("start", type=int, help="первый адрес дампа")
    parser.add_argument("end", type=int, help="последний адрес дампа")
    args = parser.parse_args(argv)
    if args.start < 0 or args.end < args.start:
        parser.error("нужно 0 <= start <= end")
    return args


def main(argv=None):
    """Точка входа интерпретатора."""
    args = parse_args(argv)
    machine = Machine()
    try:
        with open(args.binary, "rb") as file:
            machine.run(file.read())
        write_dump(args.dump, machine.memory, args.start, args.end)
    except (OSError, ValueError) as error:
        sys.exit(f"Ошибка: {error}")
    print(f"Дамп памяти сохранен: {args.dump}")


if __name__ == "__main__":
    main()
