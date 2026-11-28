
module partialproducts(
    input [3:0] a,
    input b_bit,
    output [3:0] pp
    );
    
    assign pp=a&{4{b_bit}};
    
endmodule
