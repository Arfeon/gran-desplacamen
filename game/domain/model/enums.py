from enum import Enum, auto


class Role(Enum):
    CEO = auto()
    GOVERNMENT = auto()


class Phase(Enum):
    BRETXA = 1
    ALLAU = 2
    NO_RETORN = 3

    @staticmethod
    def from_turn(turn: int) -> "Phase":
        if turn <= 4:
            return Phase.BRETXA
        if turn <= 8:
            return Phase.ALLAU
        return Phase.NO_RETORN


class GameMode(Enum):
    SOLO = auto()
    DUAL = auto()
    AI_LOCAL = auto()


class Rank(Enum):
    S = "Arquitecto del Futuro"
    A = "Gestor de la Crisis"
    B = "Guardián del Status Quo"
    C = "Cómplice del Colapso"
    F = "Fracaso Sistémico"

    @staticmethod
    def from_score(score: float) -> "Rank":
        if score > 400:
            return Rank.S
        if score >= 250:
            return Rank.A
        if score >= 100:
            return Rank.B
        if score >= 0:
            return Rank.C
        return Rank.F
