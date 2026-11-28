

class Bitboard:
    def __init__(self, data):
        self.data = data
        self.BIT_MASK = 0xFFFFFFFFFFFFFFFF

    def __or__(self, other):
        return Bitboard(self.data | other.data)

    def __and__(self, other):
        return Bitboard(self.data & other.data)

    def __invert__(self):
        return Bitboard(~self.data & self.BIT_MASK)

    def __xor__(self, other):
        return Bitboard(self.data ^ other.data)

    def set(self, position):
        self.data |= (1 << position)

    def clear(self, position):
        self.data &= ~(1 << position)

    def shift_north(self):
        return Bitboard(self.data >> 8)
    
    def shift_south(self):
        return Bitboard((self.data << 8) & self.BIT_MASK)
    
    def shift_east(self):
        return Bitboard((self.data << 1) & 0xFEFEFEFEFEFEFEFE)    

    def shift_west(self):
        return Bitboard((self.data >> 1) & 0x7F7F7F7F7F7F7F7F)

    def shift_north_east(self):
        return Bitboard((self.data >> 7) & 0xFEFEFEFEFEFEFEFE)

    def shift_north_west(self):
        return Bitboard((self.data >> 9) & 0x7F7F7F7F7F7F7F7F)

    def shift_south_east(self):
        return Bitboard((self.data << 9) & 0xFEFEFEFEFEFEFEFE)

    def shift_south_west(self):
        return Bitboard((self.data << 7) & 0x7F7F7F7F7F7F7F7F)

  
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