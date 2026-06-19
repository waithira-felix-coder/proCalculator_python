class NumberConverter:

    @staticmethod
    def decimal_to_binary(number):
        return bin(number)[2:]

    @staticmethod
    def decimal_to_octal(number):
        return oct(number)[2:]

    @staticmethod
    def decimal_to_hex(number):
        return hex(number)[2:].upper()

    @staticmethod
    def binary_to_decimal(binary):
        return int(binary, 2)

    @staticmethod
    def octal_to_decimal(octal):
        return int(octal, 8)

    @staticmethod
    def hex_to_decimal(hex_value):
        return int(hex_value, 16)

    @staticmethod
    def convert(value, from_base, to_base):
        decimal_value = int(value, from_base)

        if to_base == 2:
            return bin(decimal_value)[2:]

        if to_base == 8:
            return oct(decimal_value)[2:]

        if to_base == 10:
            return str(decimal_value)

        if to_base == 16:
            return hex(decimal_value)[2:].upper()

        raise ValueError("Unsupported base")