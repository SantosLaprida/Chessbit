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

    @classmethod
    def from_char(cls, char: str) -> PieceType:
        """Convert a FEN letter (either case) to a piece type."""
        index = "pnbrqk".find(char.lower())
        if index == -1:
            raise ValueError(f"invalid piece character: {char!r}")
        return cls(index)

    def __str__(self) -> str:
        return "pnbrqk"[self]

class Squares:
    NAME_TO_INDEX = {
        "a8": 0,  "b8": 1,  "c8": 2,  "d8": 3,  "e8": 4,  "f8": 5,  "g8": 6,  "h8": 7,
        "a7": 8,  "b7": 9,  "c7": 10, "d7": 11, "e7": 12, "f7": 13, "g7": 14, "h7": 15,
        "a6": 16, "b6": 17, "c6": 18, "d6": 19, "e6": 20, "f6": 21, "g6": 22, "h6": 23,
        "a5": 24, "b5": 25, "c5": 26, "d5": 27, "e5": 28, "f5": 29, "g5": 30, "h5": 31,
        "a4": 32, "b4": 33, "c4": 34, "d4": 35, "e4": 36, "f4": 37, "g4": 38, "h4": 39,
        "a3": 40, "b3": 41, "c3": 42, "d3": 43, "e3": 44, "f3": 45, "g3": 46, "h3": 47,
        "a2": 48, "b2": 49, "c2": 50, "d2": 51, "e2": 52, "f2": 53, "g2": 54, "h2": 55,
        "a1": 56, "b1": 57, "c1": 58, "d1": 59, "e1": 60, "f1": 61, "g1": 62, "h1": 63,
    }

    @classmethod
    def to_index(cls, name: str) -> int:
        """Return the index of a square name, e.g. "e4" -> 36."""
        if name not in cls.NAME_TO_INDEX:
            raise ValueError(f"invalid square name: {name!r}")
        return cls.NAME_TO_INDEX[name]

    @classmethod
    def to_name(cls, index: int) -> str:
        """Return the name of a square index, e.g. 36 -> "e4"."""
        for name, square in cls.NAME_TO_INDEX.items():
            if square == index:
                return name
        raise ValueError(f"invalid square index: {index}")