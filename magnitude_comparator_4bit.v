module magnitude_comparator_4bit (
    input  wire [3:0] temp,
    input  wire [3:0] setpoint,
    output wire       gt,
    output wire       eq,
    output wire       lt
);
    // Cadeia de igualdade do bit mais significativo para o menos significativo.
    wire e3 = ~(temp[3] ^ setpoint[3]);
    wire e2 = ~(temp[2] ^ setpoint[2]);
    wire e1 = ~(temp[1] ^ setpoint[1]);
    wire e0 = ~(temp[0] ^ setpoint[0]);

    assign eq = e3 & e2 & e1 & e0;

    // Caso em que a temperatura e maior que o setpoint.
    assign gt = ( temp[3] & ~setpoint[3]) |
                ( e3 &  temp[2] & ~setpoint[2]) |
                ( e3 & e2 &  temp[1] & ~setpoint[1]) |
                ( e3 & e2 & e1 &  temp[0] & ~setpoint[0]);

    // Caso em que a temperatura e menor que o setpoint.
    assign lt = (~temp[3] &  setpoint[3]) |
                ( e3 & ~temp[2] &  setpoint[2]) |
                ( e3 & e2 & ~temp[1] &  setpoint[1]) |
                ( e3 & e2 & e1 & ~temp[0] &  setpoint[0]);
endmodule
