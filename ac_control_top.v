module ac_control_top (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       on,
    input  wire [3:0] temp,
    input  wire [3:0] setpoint,
    output wire       gt,
    output wire       eq,
    output wire       lt,
    output wire       mode_off,
    output wire       mode_fan,
    output wire       mode_cool,
    output wire [1:0] state
);
    magnitude_comparator_4bit u_cmp (
        .temp(temp),
        .setpoint(setpoint),
        .gt(gt),
        .eq(eq),
        .lt(lt)
    );

    ac_controller_fsm u_fsm (
        .clk(clk),
        .rst_n(rst_n),
        .on(on),
        .gt(gt),
        .eq(eq),
        .lt(lt),
        .mode_off(mode_off),
        .mode_fan(mode_fan),
        .mode_cool(mode_cool),
        .state(state)
    );
endmodule
