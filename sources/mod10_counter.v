// Code your design here
`timescale 1ns/1ps
module mod10_counter (
    input  wire       clk,
    input  wire       rst_n,   // active-low async reset
    input  wire       en,      // enable
    output reg  [3:0] q,       // 4-bit count (0..9)
    output reg        carry    // pulse high for one clock when rolling 9->0
);
// TODO : Implement functionality
endmodule