from bitboard import Bitboard

class Board:
    def __init__(self):
        self.white_pawns = Bitboard(0)
        self.black_pawns = Bitboard(0)
        self.white_knights = Bitboard(0)
        self.black_knights = Bitboard(0)
        self.white_bishops = Bitboard(0)
        self.black_bishops = Bitboard(0)
        self.white_rooks = Bitboard(0)
        self.black_rooks = Bitboard(0)
        self.white_queens = Bitboard(0)
        self.black_queens = Bitboard(0)
        self.white_kings = Bitboard(0)
        self.black_kings = Bitboard(0)

    @property
    def white_pieces(self):
        return (self.white_pawns | self.white_knights | self.white_bishops
                | self.white_rooks | self.white_queens | self.white_kings)

    @property
    def black_pieces(self):
        return (self.black_pawns | self.black_knights | self.black_bishops
                | self.black_rooks | self.black_queens | self.black_kings)

    @property
    def pieces(self):
        return self.white_pieces | self.black_pieces

    def create_initial_board(self):

        self.white_pawns.data = 0x00FF000000000000
        self.black_pawns.data = 0xFF00

        self.white_rooks.data = (1<<56) | (1<<63)
        self.black_rooks.data = (1<<0) | (1<<7)

        self.white_knights.data = (1<<57) | (1<<62)
        self.black_knights.data = (1<<1) | (1<<6)

        self.white_bishops.data = (1<<58) | (1<<61)
        self.black_bishops.data = (1<<2) | (1<<5)

        self.white_queens.data = (1<<59)
        self.black_queens.data = (1<<3)

        self.white_kings.data = (1<<60)
        self.black_kings.data = (1<<4)


    def __str__(self):
        count = 0
        s = ""
        for rank in range(8):
            for column in range(8):
                bit = 1 << count
                if bit & self.pieces.data:
                    if bit & self.white_pawns.data:
                        s += "P"
                    if bit & self.white_knights.data:
                        s += "N"
                    if bit & self.white_bishops.data:
                        s += "B"
                    if bit & self.white_rooks.data:
                        s += "R"
                    if bit & self.white_queens.data:
                        s += "Q"
                    if bit & self.white_kings.data:
                        s += "K"
                    if bit & self.black_pawns.data:
                        s += "p"
                    if bit & self.black_knights.data:
                        s += "n"
                    if bit & self.black_bishops.data:
                        s += "b"
                    if bit & self.black_rooks.data:
                        s += "r"
                    if bit & self.black_queens.data:
                        s += "q"
                    if bit & self.black_kings.data:
                        s += "k"
                else:
                    s += "-"
                count += 1
            s += "\n"
        return s