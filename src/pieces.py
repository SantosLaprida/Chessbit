from core import Color, PieceType
from bitboard import Bitboard


class Pieces:
    def __init__(self) -> None:
        self.boards = [[Bitboard(0) for _ in PieceType] for _ in Color]

    @classmethod
    def from_placement(cls, fen):
        pieces = cls()
        placement = fen.placement
        ranks = placement.split("/")
        square = 0
        for rank in ranks:
            for c in rank:
                if not c.isdigit():
                    if c.isupper():
                        piece = PieceType.from_char(c)
                        color = Color.WHITE
                    else:
                        piece = PieceType.from_char(c)
                        color = Color.BLACK
                    pieces.boards[color][piece].set(square)
                    square += 1
                else:
                    square += int(c)

        return pieces

    def piece_at(self, square):
        """Return (color, piece_type) on this square, or None if it's empty."""
        bit = 1 << square
        for color in Color:
            for piece in PieceType:
                if self.boards[color][piece].data & bit:
                    return color, piece
        return None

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