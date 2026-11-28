module fulladder(
    input a,
    input b,
    input cin,
    output sum,
    output cout
);

    wire s1, c1, c2;

    halfadder ha1 (
        .a(a),
        .b(b),
        .sum(s1),
        .carry(c1)
    );

    halfadder ha2 (
        .a(s1),
        .b(cin),
        .sum(sum),
        .carry(c2)
    );

    assign cout = c1 | c2;

endmodule
