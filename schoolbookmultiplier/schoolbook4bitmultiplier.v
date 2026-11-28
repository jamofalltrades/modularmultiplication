module schoolbook4bitmultiplier(
    input [3:0] a,
    input [3:0] b,
    output [7:0] p
    );
    
    wire [3:0] pp0, pp1, pp2, pp3;
    
    partialproducts partial0 (
        .a(a),
        .b_bit(b[0]),
        .pp(pp0)
        );
    
    partialproducts partial1 (
        .a(a),
        .b_bit(b[1]),
        .pp(pp1)
        );
    
    partialproducts partial2 (
        .a(a),
        .b_bit(b[2]),
        .pp(pp2)
        );
        
    partialproducts partial3 (
        .a(a),
        .b_bit(b[3]),
        .pp(pp3)
        );
        
    wire[7:0] row0, row1, row2, row3,s1,s2,s3;
    assign row0={4'b0000, pp0};
    assign row1={3'b000, pp1, 1'b0};
    assign row2 = {2'b00, pp2, 2'b00};
    assign row3 = {1'b0, pp3, 3'b000};
    
    
    adder add0 (
    .x(row0),
    .y(row1),
    .sum(s1)
);
    
    adder add1 (
    .x(s1),
    .y(row2),
    .sum(s2)
);
    
    adder add3 (
    .x(s2),
    .y(row3),
    .sum(s3)
);
    
    assign p=s3;
    
endmodule
