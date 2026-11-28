from dataclasses import dataclass

from core import Color, PieceType, Squares


@dataclass(frozen=True)
class Fen:
    placement: str
    side_to_move: Color
    castling: str            
    en_passant: int | None   
    halfmove_clock: int
    fullmove_number: int

    @classmethod
    def parse(cls, text: str) -> Fen:
        fields = text.split()
        if len(fields) != 6:
            raise ValueError(f"FEN needs 6 fields, got {len(fields)}")
        placement, side, castling, ep, half, full = fields

        if side not in ("w", "b"):
            raise ValueError(f"invalid side to move: {side!r}")

        return cls(
            placement=placement,
            side_to_move=Color.WHITE if side == "w" else Color.BLACK,
            castling=castling,
            en_passant=None if ep == "-" else Squares.to_index(ep),
            halfmove_clock=int(half),
            fullmove_number=int(full),
        )

    def __str__(self) -> str:
        ep = "-" if self.en_passant is None else Squares.to_name(self.en_passant)
        return (f"{self.placement} {self.side_to_move!s} {self.castling} "
                f"{ep} {self.halfmove_clock} {self.fullmove_number}")