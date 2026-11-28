module tb_schoolbook4bitmultiplier;

    reg [3:0] a, b;
    wire [7:0] p;

    integer i, j;
    integer errors;

    schoolbook4bitmultiplier dut (
        .a(a),
        .b(b),
        .p(p)
    );

    initial begin
        errors = 0;

        for (i = 0; i < 16; i = i + 1) begin
            for (j = 0; j < 16; j = j + 1) begin

                a = i;
                b = j;

                #10;

                if (p !== (i * j)) begin
                    $display("FAIL: %d x %d = %d (expected %d)",
                             i, j, p, i*j);
                    errors = errors + 1;
                end

            end
        end

        if (errors == 0)
            $display("ALL 256 TESTS PASSED!");

        else
            $display("%d TESTS FAILED", errors);

        $finish;
    end
   

endmodule
