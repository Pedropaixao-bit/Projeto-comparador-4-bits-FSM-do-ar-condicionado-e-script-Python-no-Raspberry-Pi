module ac_controller_fsm (
    input  wire clk,
    input  wire rst_n,
    input  wire on,
    input  wire gt,
    input  wire eq,
    input  wire lt,
    output wire mode_off,
    output wire mode_fan,
    output wire mode_cool,
    output reg  [1:0] state
);
    localparam S_OFF  = 2'b00;
    localparam S_FAN  = 2'b01;
    localparam S_COOL = 2'b10;

    reg [1:0] next_state;

    // Logica combinacional de proximo estado.
    always @(*) begin
        // Valor padrao seguro para estado invalido e casos nao tratados.
        next_state = S_OFF;

        if (!on) begin
            next_state = S_OFF;
        end else if (gt) begin
            next_state = S_COOL;
        end else if (eq) begin
            next_state = S_FAN;
        end else if (lt) begin
            next_state = S_OFF;
        end else begin
            // Se as saidas do comparador forem invalidas, mantem o estado atual.
            next_state = state;
        end
    end

    // Registrador de estado (2 flip-flops D representados por state[1:0]).
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= S_OFF;
        end else begin
            state <= next_state;
        end
    end

    // Saidas de Moore baseadas no estado registrado.
    assign mode_off  = (state == S_OFF);
    assign mode_fan  = (state == S_FAN);
    assign mode_cool = (state == S_COOL);
endmodule
