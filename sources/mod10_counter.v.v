// Code your design here
`timescale 1ns/1ps
module mod10_counter (
    input  wire       clk,
    input  wire       rst_n,   // active-low async reset
    input  wire       en,      // enable
    output reg  [3:0] q,       // 4-bit count (0..9)
    output reg        carry    // pulse high for one clock when rolling 9->0
);
    // Async reset, sync counter
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            q     <= 4'd0;
            carry <= 1'b0;
        end else begin
            if (en) begin
                if (q == 4'd9) begin
                    q     <= 4'd0;
                    carry <= 1'b1;
                end else begin
                    q     <= q + 4'd1;
                    carry <= 1'b0;
                end
            end else begin
                q     <= q;      // hold state
                carry <= 1'b0;   // carry always low when disabled
            end
        end
    end
endmodule