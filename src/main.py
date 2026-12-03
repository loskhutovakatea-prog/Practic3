"""Ассемблер УВМ: разбор CSV и построение промежуточного представления."""

import argparse
import csv
import sys

from spec import OPCODES, OPERAND_BITS

FIELDS_PER_LINE = 2


def parse_row(row, line):
    """Преобразовать строку CSV в команду вида {"op", "a", "b"}."""
    if len(row) != FIELDS_PER_LINE:
        raise ValueError(f"строка {line}: нужно два поля: команда,число")
    name = row[0].strip().lower()
    if name not in OPCODES:
        raise ValueError(f"строка {line}: неизвестная команда '{name}'")
    try:
        operand = int(row[1].strip())
    except ValueError:
        raise ValueError(f"строка {line}: B должно быть целым числом")
    limit = 1 << OPERAND_BITS[name]
    if operand not in range(limit):
        raise ValueError(f"строка {line}: B вне диапазона 0..{limit - 1}")
    return {"op": name, "a": OPCODES[name], "b": operand}


def parse_program(text):
    """Разобрать текст программы. Пустые строки и строки с # пропускаются."""
    program = []
    for line, row in enumerate(csv.reader(text.splitlines()), start=1):
        if not row or row[0].lstrip().startswith("#"):
            continue
        program.append(parse_row(row, line))
    return program


def format_fields(program):
    """Представить команды в формате полей, как в тесте спецификации."""
    return "\n".join(f"(A={c['a']}, B={c['b']})" for c in program)


def parse_args(argv):
    """Разобрать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="исходный файл CSV")
    parser.add_argument("output", help="двоичный файл-результат")
    parser.add_argument("--test", action="store_true",
                        help="режим тестирования")
    return parser.parse_args(argv)


def main(argv=None):
    """Точка входа ассемблера."""
    args = parse_args(argv)
    try:
        with open(args.source, encoding="utf-8-sig") as file:
            program = parse_program(file.read())
    except (OSError, ValueError) as error:
        sys.exit(f"Ошибка: {error}")
    if args.test:
        print(format_fields(program))


if __name__ == "__main__":
    main()
