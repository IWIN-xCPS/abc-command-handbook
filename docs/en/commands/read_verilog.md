# `read_verilog`

[简体中文](../../zh/commands/read_verilog.md)

Read ABC’s supported structural Verilog subset into the regular workspace using the selected top module.

![and.v → Parse assign y = a & b → One AND driving y · The top module gate2 has two inputs and one output. Compare it with and.blif using cec.](../figures/read_verilog.svg)

## When to use

Use this for simple gate-level netlists, continuous assignments, or checking regular [`write_verilog`](write_verilog.md) output. The standard alias is `rv`.

## Quick start

```abc
read_verilog examples/flows/and.v
print_stats
cec examples/flows/and.blif
```

The line `assign y = a & b` in `and.v` describes a two-input AND. Look for `gate2`, `i/o = 2/1` and `nd = 1`. [`cec`](cec.md) confirms equivalence with the BLIF implementation.

```abc
read examples/pilot.blif
strash
write_verilog net.v
read_verilog net.v
strash
print_stats
cec examples/pilot.blif
```

After reloading `net.v`, use [`strash`](strash.md) to expand the expressions into an AIG. This example has 20 ANDs at seven levels and matches the original.

## How it works

### From modules to a network

`Ver_ParseFile` parses module definitions, recognizing ports, wires, gate instances and supported expressions. In the first example, `a,b` feed `a ∧ b` and the result drives `y`. Input `01` gives 0 and `11` gives 1.

`Io_ReadVerilog` finds root modules that no other module instantiates. With several candidates, it reports them and takes the first. The regular `Io_Read` path then flattens hierarchy as needed and converts the result to a logic network. Success replaces the old network and clears verification status.

## Options

`read_verilog [-mcbh] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Verilog netlist file. |
| `-m` | Off | Use mapped-netlist mode. Load the matching cell library first. |
| `-c` | On | Check the network while reading. |
| `-b` | Off | Represent hierarchy boundaries with barrier buffers. |
| `-h` | — | Print usage. |

## Pitfalls

- The grammar is limited. Elaborate complex behavioral RTL, generate constructs or SystemVerilog into a compatible netlist with a suitable front end first.
- There is no top selection option. Separate testbenches from the design and check the reported module, ports and registers.
- Mixing mapped cells with logic assignments in one network can fail. Check library, instance names and pins before converting the netlist.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L139) · `io.c`
- [Command options and replacement](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1652-L1704) · `io.c`
- [Top selection](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadVerilog.c#L48-L86) · `ioReadVerilog.c`
- [Mixed mapping and logic checks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/ver/verCore.c#L358-L396) · `verCore.c`
- [Module item dispatch](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/ver/verCore.c#L478-L543) · `verCore.c`
- [Hierarchy and logic conversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L241-L306) · `ioUtil.c`
