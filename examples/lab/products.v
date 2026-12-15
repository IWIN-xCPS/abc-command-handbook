module products (a, b, c, y, z);
  input [3:0] a, b, c;
  output [7:0] y, z;
  assign y = a * b;
  assign z = a * c;
endmodule
