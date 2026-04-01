# Logica equivalente ao Verilog: comparador 4 bits + FSM do ar-condicionado.

from __future__ import annotations

# Codificacao de estados (igual ao HDL)
S_DESLIGADO = 0b00
S_VENTILAR = 0b01
S_RESFRIAR = 0b10


def comparador_magnitude_4bits(temp: int, setpoint: int) -> tuple[bool, bool, bool]:
    """
    Retorna (gt, eq, lt) com temp e setpoint em 0..15 (4 bits sem sinal).
    Equivale a magnitude_comparator_4bit.v
    """
    t = temp & 0xF
    s = setpoint & 0xF

    t3, t2, t1, t0 = (t >> 3) & 1, (t >> 2) & 1, (t >> 1) & 1, t & 1
    s3, s2, s1, s0 = (s >> 3) & 1, (s >> 2) & 1, (s >> 1) & 1, s & 1

    # XNOR por bit (cadeia de igualdade), igual ao modulo .v
    e3 = t3 == s3
    e2 = t2 == s2
    e1 = t1 == s1
    e0 = t0 == s0

    eq = e3 and e2 and e1 and e0

    gt = (
        (t3 and not s3)
        or (e3 and t2 and not s2)
        or (e3 and e2 and t1 and not s1)
        or (e3 and e2 and e1 and t0 and not s0)
    )
    lt = (
        ((not t3) and s3)
        or (e3 and (not t2) and s2)
        or (e3 and e2 and (not t1) and s1)
        or (e3 and e2 and e1 and (not t0) and s0)
    )
    return gt, eq, lt


def temperatura_para_4bits(
    celsius: float,
    c_min: float = 10.0,
    c_max: float = 35.0,
) -> int:
    """
    Mapeia temperatura real para 0..15 (4 bits), para alinhar ao projeto digital.
    Valores fora do intervalo saturam nos extremos.
    """
    if c_max <= c_min:
        return 0
    x = (celsius - c_min) / (c_max - c_min)
    x = max(0.0, min(1.0, x))
    return int(round(x * 15.0)) & 0xF


class FSMControleAC:
    """
    Um 'tick' de clock = uma chamada a tick() apos atualizar gt/eq/lt.
    Equivale a ac_controller_fsm.v (2 bits de estado = 2 flip-flops D).
    """

    def __init__(self) -> None:
        self._estado = S_DESLIGADO

    @property
    def estado(self) -> int:
        return self._estado

    def reset(self) -> None:
        self._estado = S_DESLIGADO

    def tick(self, ligado: bool, gt: bool, eq: bool, lt: bool) -> None:
        if not ligado:
            proximo = S_DESLIGADO
        elif gt:
            proximo = S_RESFRIAR
        elif eq:
            proximo = S_VENTILAR
        elif lt:
            proximo = S_DESLIGADO
        else:
            proximo = self._estado
        self._estado = proximo

    def modos(self) -> tuple[bool, bool, bool]:
        """Retorna (modo_desligado, modo_ventilar, modo_resfriar)."""
        return (
            self._estado == S_DESLIGADO,
            self._estado == S_VENTILAR,
            self._estado == S_RESFRIAR,
        )
