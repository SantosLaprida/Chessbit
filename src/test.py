from bitboard import Bitboard
from board import Board




bit = Bitboard(0)

bit.set(0)
bit.set(1)

bit.set(35)
bit.set(63)
bit.set(7)
bit.set(56)


print(bit)
bit = bit.shift_west()

print(bit)

#python src/test.py