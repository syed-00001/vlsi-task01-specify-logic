// Combinational. reset is active-high and overrides all other inputs.
module controller (
    input  wire reset, enable, input_a, input_b,
    output wire y
);
    assign y = ~reset & enable & input_a & input_b;
endmodule
