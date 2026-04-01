# Controle de Temperatura - Logica Digital (Verilog)

Este projeto implementa:

- Comparador de magnitude de 4 bits (`temp` vs `setpoint`)
- FSM de controle do ar-condicionado com 3 modos:
  - `OFF` (desligado)
  - `FAN` (apenas ventilar)
  - `COOL` (resfriar)

## Arquivos

- `magnitude_comparator_4bit.v`: comparador 4 bits (`gt`, `eq`, `lt`)
- `ac_controller_fsm.v`: FSM com registrador de estado (2 FF tipo D)
- `ac_control_top.v`: modulo de topo que integra comparador + FSM
- `tb_ac_control_top.v`: testbench basico

## Politica da FSM

Com `on = 1`:

- `temp > setpoint` -> `COOL`
- `temp = setpoint` -> `FAN`
- `temp < setpoint` -> `OFF`

Com `on = 0`:

- vai para `OFF` em qualquer estado

## Codificacao de estados

- `OFF`  = `2'b00`
- `FAN`  = `2'b01`
- `COOL` = `2'b10`

## Sobre os flip-flops

O sinal `state[1:0]` representa 2 flip-flops D:

- Na borda de subida do clock, `state <= next_state`
- Em reset assincro ativo em zero (`rst_n = 0`), `state = OFF`

Assim, os flip-flops armazenam o estado atual da FSM entre ciclos de clock.
