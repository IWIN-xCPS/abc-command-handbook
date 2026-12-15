# `write_verilog`

[简体中文](../../zh/commands/write_verilog.md)

Export the current network as Verilog expressions, mapped cells or LUT instances of a chosen width.

![Current network → Select Verilog encoding → Expressions, cells or LUTs · After if -K 4, use write_verilog -K 4 to emit four-input LUT instances. The writer leaves the current network in place.](../figures/write_verilog.svg)

## When to use

Use this to hand a netlist to an HDL tool or inspect each LUT’s truth table and wiring. The default handles regular expressions. Choose `-K` for explicit LUT instances. The standard alias is `wv`.

## Quick start

```abc
read examples/pilot.blif
strash
write_verilog network.v
read_verilog network.v
cec examples/pilot.blif
```

Reload the regular output with [`read_verilog`](read_verilog.md). [`cec`](cec.md) confirms equivalence with the BLIF after structural hashing.

```abc
read examples/pilot.blif
strash
if -K 4
write_verilog -K 4 lut.v
print_stats
```

[`if -K 4`](if.md) selects a four-input LUT cover. The command `write_verilog -K 4` emits four-input instances. The in-memory network has seven nodes at depth three according to `print_stats`. Open `lut.v` to find seven `lut4` instances.

## How it works

### Decode a LUT truth table

The second example implements each LUT with `assign out = TT[in]`. A four-bit address selects one of the 16 bits of `TT`. The instance driving `parity` uses `16'h9696` and concatenates its inputs as `{1'b0,k,d,c}`.

For `k,d,c=0,1,1` the address is 3. Bit 3 of the low hex digit 6 (binary 0110) gives 0. With only `c=1` the address is 1 and the result is 1. This LUT computes odd parity.

The regular writer builds a temporary netlist and converts functions to local AIG expressions as needed. The LUT path first checks that each node fits the requested input width, then emits modules and instances.

## Options

`write_verilog [-K num] [-famnh] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Destination Verilog path. |
| `-K` | None | Represent nodes as K-input LUT instances, for K from 2 to 6. |
| `-f` | Off | Use fixed format and force K to 6. |
| `-a` | Off | Use ANDs and inversions for regular expressions, avoiding explicit XORs and multiplexers. |
| `-m` | On | Include LUT module definitions by default. Specify once to omit them. |
| `-n` | Off | Use generic output names with extra continuous assignments. |
| `-h` | — | Print usage. |

## Pitfalls

- `-K` does not perform technology mapping. A node with too many inputs prevents export. Map to the required width first.
- When omitting module definitions, provide matching modules downstream. The regular reader accepts limited syntax. The second example checks the emitted text and in-memory statistics only.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L171) · `io.c`
- [Option precedence and dispatch](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3925-L4001) · `io.c`
- [Regular export](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L60-L101) · `ioWriteVerilog.c`
- [LUT module definitions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L799-L813) · `ioWriteVerilog.c`
- [Truth tables and pin order](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L837-L919) · `ioWriteVerilog.c`
- [Fanin checks and module emission](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L985-L1025) · `ioWriteVerilog.c`
