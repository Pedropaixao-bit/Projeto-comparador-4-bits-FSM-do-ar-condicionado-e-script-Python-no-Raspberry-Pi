#!/usr/bin/env python3
"""
Controle no Raspberry Pi: le temperatura (DHT22), converte para 4 bits,
compara com setpoint e atualiza a FSM (mesma logica do projeto Verilog).

Substitua ler_dht22_celsius() pelo seu codigo de sensor se ja tiver um.
"""

from __future__ import annotations

import argparse
import sys
import time

from ac_control_logic import FSMControleAC, comparador_magnitude_4bits, temperatura_para_4bits


def ler_dht22_celsius(pin: int) -> float:
    """
    Le DHT22. Tente bibliotecas comuns; ajuste conforme sua instalacao no Pi.
    """
    try:
        import Adafruit_DHT  # type: ignore

        umidade, temp = Adafruit_DHT.read_retry(Adafruit_DHT.DHT22, pin)
        if temp is not None:
            return float(temp)
    except Exception:
        pass

    try:
        import board  # type: ignore
        import adafruit_dht  # type: ignore

        # Mapeamento BCM -> objeto board: ex. GPIO4 -> board.D4
        dht = adafruit_dht.DHT22(getattr(board, f"D{pin}"))
        t = dht.temperature
        if t is not None:
            return float(t)
    except Exception:
        pass

    raise RuntimeError(
        "Nao foi possivel ler o DHT22. Instale 'Adafruit-DHT' ou "
        "'adafruit-circuitpython-dht' e configure o pino, ou implemente ler_dht22_celsius()."
    )


def main() -> None:
    p = argparse.ArgumentParser(description="Controle AC: DHT22 + comparador + FSM (4 bits)")
    p.add_argument("--pin", type=int, default=4, help="GPIO BCM do DHT22 (padrao 4)")
    p.add_argument("--setpoint", type=int, default=8, help="Setpoint 0..15 (4 bits)")
    p.add_argument("--ligado", action="store_true", help="Sistema ligado (equivalente a on=1)")
    p.add_argument("--sim", type=float, metavar="C", help="Simular temperatura em C (sem hardware)")
    p.add_argument("--intervalo", type=float, default=2.0, help="Segundos entre leituras")
    p.add_argument("--c-min", type=float, default=10.0, help="Celsius minimo para mapear em 4 bits")
    p.add_argument("--c-max", type=float, default=35.0, help="Celsius maximo para mapear em 4 bits")
    args = p.parse_args()

    if not 0 <= args.setpoint <= 15:
        print("setpoint deve estar entre 0 e 15", file=sys.stderr)
        sys.exit(1)

    fsm = FSMControleAC()
    fsm.reset()

    print("Ctrl+C para sair.")
    try:
        while True:
            if args.sim is not None:
                c = args.sim
            else:
                c = ler_dht22_celsius(args.pin)

            temp4 = temperatura_para_4bits(c, args.c_min, args.c_max)
            gt, eq, lt = comparador_magnitude_4bits(temp4, args.setpoint)
            fsm.tick(args.ligado, gt, eq, lt)
            off, fan, cool = fsm.modos()

            print(
                f"temp={c:.1f}C -> 4b={temp4:04b} ({temp4}) | "
                f"setpoint={args.setpoint:04b} | gt={int(gt)} eq={int(eq)} lt={int(lt)} | "
                f"modo: OFF={off} VENT={fan} RESF={cool}"
            )
            time.sleep(args.intervalo)
    except KeyboardInterrupt:
        print("\nEncerrado.")


if __name__ == "__main__":
    main()
