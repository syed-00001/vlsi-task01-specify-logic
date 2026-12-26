`timescale 1ns/1ns
module controller_tb;
    reg reset, enable, input_a, input_b;
    wire y;
    integer i, errors;
    controller dut (.reset(reset), .enable(enable), .input_a(input_a), .input_b(input_b), .y(y));
    initial begin
        errors = 0;
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            #10;
            $display("rst=%b en=%b a=%b b=%b y=%b", reset, enable, input_a, input_b, y);
            if (y !== (i == 7)) errors = errors + 1;
        end
        $display("errors=%0d", errors);
        $finish;
    end
endmodule
