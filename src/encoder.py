"""Перевод промежуточного представления в машинный код."""

from spec import OPCODE_BITS, SIZES


def encode_command(command):
    """Закодировать одну команду в байты (little-endian)."""
    word = command["a"] | (command["b"] << OPCODE_BITS)
    return word.to_bytes(SIZES[command["op"]], "little")


def encode_program(program):
    """Закодировать всю программу."""
    return b"".join(encode_command(command) for command in program)


def format_bytes(data):
    """Представить байты в виде 0x71, 0x5A, ..."""
    return ", ".join(f"0x{byte:02X}" for byte in data)
