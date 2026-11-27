from enum import IntEnum

from bitboard import Bitboard


class Color(IntEnum):
    WHITE = 0
    BLACK = 1


class PieceType(IntEnum):
    PAWN = 0
    KNIGHT = 1
    BISHOP = 2
    ROOK = 3
    QUEEN = 4
    KING = 5


class Pieces:
    def __init__(self) -> None:
        self.boards = [[Bitboard(0) for _ in PieceType] for _ in Color]

    def get(self, color: Color, piece: PieceType) -> Bitboard:
        return self.boards[color][piece]

    def add(self, color: Color, piece: PieceType, square: int) -> None:
        self.boards[color][piece].set_square(square)

    def occupancy(self, color: Color) -> Bitboard:
        result = Bitboard()
        for bb in self.boards[color]:
            result = result | bb
        return result

    @property
    def all_pieces(self) -> Bitboard:
        return self.occupancy(Color.WHITE) | self.occupancy(Color.BLACK)