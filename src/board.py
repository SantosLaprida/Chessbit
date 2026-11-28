from bitboard import Bitboard
from core import Color, PieceType, Squares
from pieces import Pieces

class Board:
    def __init__(self):
        self.pieces = Pieces()
        self.side_to_move = Color.WHITE
        self.castling = "-"
        self.en_passant = None
        self.halfmove_clock = 0
        self.fullmove_number = 1

    @classmethod
    def from_fen(cls, fen):
        board = cls()
        board.pieces = Pieces.from_placement(fen)
        board.side_to_move = fen.side_to_move
        board.castling = fen.castling
        board.en_passant = fen.en_passant
        board.halfmove_clock = fen.halfmove_clock
        board.fullmove_number = fen.fullmove_number
        return board

    @property
    def all_pieces(self) -> Bitboard:
        return self.occupancy(Color.WHITE) | self.occupancy(Color.BLACK)

    def get(self, color, piece_type):
        return self.pieces.get(color, piece_type)

    def occupancy(self, color: Color) -> Bitboard:
        return self.pieces.occupancy(color)

    def get_square_from_name(self, name: str) -> int:
        file = ord(name[0]) - ord('a')
        rank = 8 - int(name[1])
        return rank * 8 + file

    def __str__(self):
        lines = []
        for row in range(8):
            cells = []
            for file in range(8):
                square = row * 8 + file
                found = self.pieces.piece_at(square)
                if found is None:
                    cells.append(".")
                else:
                    color, piece = found
                    char = str(piece)
                    cells.append(char.upper() if color == Color.WHITE else char)
            lines.append(f"{8 - row} " + " ".join(cells))
        lines.append("  a b c d e f g h")
        lines.append("")

        side = "w" if self.side_to_move == Color.WHITE else "b"
        if self.en_passant is None:
            en_passant = "-"
        else:
            en_passant = Squares.to_name(self.en_passant)

        lines.append(f"Side to move: {side}")
        lines.append(f"Castling: {self.castling}")
        lines.append(f"En passant: {en_passant}")
        lines.append(f"Halfmove clock: {self.halfmove_clock}")
        lines.append(f"Fullmove number: {self.fullmove_number}")
        return "\n".join(lines)