module adder(
    input  [7:0] x,
    input  [7:0] y,
    output [7:0] sum
);

    wire [7:0] carry;

    halfadder ha0 (
        .a(x[0]),
        .b(y[0]),
        .sum(sum[0]),
        .carry(carry[0])
    );

    fulladder fa1 (
        .a(x[1]), .b(y[1]), .cin(carry[0]),
        .sum(sum[1]), .cout(carry[1])
    );

    fulladder fa2 (
        .a(x[2]), .b(y[2]), .cin(carry[1]),
        .sum(sum[2]), .cout(carry[2])
    );

    fulladder fa3 (
        .a(x[3]), .b(y[3]), .cin(carry[2]),
        .sum(sum[3]), .cout(carry[3])
    );

    fulladder fa4 (
        .a(x[4]), .b(y[4]), .cin(carry[3]),
        .sum(sum[4]), .cout(carry[4])
    );

    fulladder fa5 (
        .a(x[5]), .b(y[5]), .cin(carry[4]),
        .sum(sum[5]), .cout(carry[5])
    );

    fulladder fa6 (
        .a(x[6]), .b(y[6]), .cin(carry[5]),
        .sum(sum[6]), .cout(carry[6])
    );

    fulladder fa7 (
        .a(x[7]), .b(y[7]), .cin(carry[6]),
        .sum(sum[7]), .cout(carry[7])
    );

endmodule
