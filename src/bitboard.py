

class Bitboard:
    def __init__(self, data):
        self.data = data

    def __or__(self, other):
        return Bitboard(self.data | other.data)

    def __and__(self, other):
        return Bitboard(self.data & other.data)

    def __invert__(self):
        return Bitboard(~self.data & 0xFFFFFFFFFFFFFFFF)

    def __xor__(self, other):
        return Bitboard(self.data ^ other.data)

    def __lshift__(self, bits):
        return Bitboard((self.data << bits) & 0xFFFFFFFFFFFFFFFF)

    def __rshift__(self, bits):
        return Bitboard(self.data >> bits)

    def set(self, position):
        self.data |= (1 << position)

    def clear(self, position):
        self.data &= ~(1 << position)

  
    def __str__(self):
        result = ""
        count = 0
        for rank in range(8):
            for file in range(8):
                bit = 1 << count
                if bit & self.data:
                    result += "1"
                else:
                    result += "."
                count += 1
            result += "\n"
             
        return result