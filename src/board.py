from bitboard import Bitboard
from pieces import Pieces

class Board:
    def __init__(self):
        self.pieces = Pieces()

    def get(self, color, piece_type):
        return self.pieces.get(color, piece_type)

    def occupancy(self, color: Color) -> Bitboard:
        result = Bitboard()
        for bb in self.boards[color]:
            result = result | bb
        return result

    @property
    def all_pieces(self) -> Bitboard:
        return self.occupancy(Color.WHITE) | self.occupancy(Color.BLACK)

      