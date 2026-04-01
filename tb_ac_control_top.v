`timescale 1ns/1ps

module tb_ac_control_top;
    reg        clk;
    reg        rst_n;
    reg        on;
    reg  [3:0] temp;
    reg  [3:0] setpoint;

    wire gt;
    wire eq;
    wire lt;
    wire mode_off;
    wire mode_fan;
    wire mode_cool;
    wire [1:0] state;

    ac_control_top dut (
        .clk(clk),
        .rst_n(rst_n),
        .on(on),
        .temp(temp),
        .setpoint(setpoint),
        .gt(gt),
        .eq(eq),
        .lt(lt),
        .mode_off(mode_off),
        .mode_fan(mode_fan),
        .mode_cool(mode_cool),
        .state(state)
    );

    // Clock equivalente a 100 MHz.
    always #5 clk = ~clk;

    initial begin
        clk      = 1'b0;
        rst_n    = 1'b0;
        on       = 1'b0;
        temp     = 4'd0;
        setpoint = 4'd8;

        #20;
        rst_n = 1'b1;

        // Liga o sistema com temperatura abaixo do setpoint -> OFF
        #10;
        on   = 1'b1;
        temp = 4'd6;

        // temp == setpoint -> FAN (apenas ventilacao)
        #20;
        temp = 4'd8;

        // temp > setpoint -> COOL (resfriamento)
        #20;
        temp = 4'd10;

        // Volta para temperatura igual ao setpoint -> FAN
        #20;
        temp = 4'd8;

        // Desliga o sistema -> OFF
        #20;
        on = 1'b0;

        #20;
        $finish;
    end
endmodule
