# `write_aiger`

[简体中文](../../zh/commands/write_aiger.md)

Write the regular workspace AIG as binary AIGER, optionally retaining port names.

![Balanced AIG → Include symbols with -s → optimized.aig · Retaining port names lets cec match input and output signals to the original BLIF by name.](../figures/write_aiger.svg)

## When to use

Use this after [`strash`](strash.md) or optimization to save a graph. Prefer `-s` for later name-based comparison with the source. The standard alias is `wa`.

## Quick start

```abc
read examples/pilot.blif
strash
balance
write_aiger -s optimized.aig
cec examples/pilot.blif optimized.aig
```

The flag `-s` writes symbols. [`cec`](cec.md) can match `optimized.aig` with the original BLIF by name and confirms equivalence.

```abc
read examples/pilot.blif
strash
write_aiger unnamed.aig
read_aiger unnamed.aig
print_stats
cec -n examples/pilot.blif
```

The default omits names. [`read_aiger`](read_aiger.md) restores `and = 20`. Port order is known to match here, so `cec -n` compares positions and confirms equivalence.

## How it works

### How structure and symbols are separated

The writer numbers inputs, register outputs and AND nodes. The low bit of a literal encodes negation. For an AND, the writer records the gate literal minus the larger fanin literal, then the difference of the two fanins. An AND with literal 6 and fanins 4 and 2 gives differences 2 and 2.

Connectivity depends only on indices. Names are additional symbol records, so the logic can be reconstructed without them. The regular writer also distinguishes registers initialized to 0, 1 or unspecified.

## Options

`write_aiger [-scuqvh] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Destination, usually ending in `.aig`. |
| `-s` | Off | Write interface symbols. |
| `-c` | Off | Select ABC’s compact `aig2` encoding. |
| `-u` | Off | Write a canonicalized graph copy. Disables `-s`, `-c` and `-q`. |
| `-q` | Off | Preserve structural choices through the ABC9 `q` extension. |
| `-v` | Off | Pass verbosity to canonicalization under `-u`. |
| `-h` | — | Print usage. |

## Pitfalls

- The network must already be an AIG. To retain LUT boundaries after [`if`](if.md), consider [`write_blif`](write_blif.md).
- The compact path requires zero-initialized registers. Check downstream support for `aig2` and `q`.
- A name-matching failure alone says nothing about functional equality. Verify input, output and register order before positional comparison.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L151) · `io.c`
- [Preconditions and canonicalization](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2299-L2382) · `io.c`
- [Option overrides, numbering and header](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteAiger.c#L767-L850) · `ioWriteAiger.c`
- [Initial values, literals and deltas](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteAiger.c#L853-L954) · `ioWriteAiger.c`
- [Symbols and choice extension](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteAiger.c#L955-L992) · `ioWriteAiger.c`

- [The AIGER And-Inverter Graph (AIG) Format](https://fmv.jku.at/papers/Biere-FMV-TR-07-1.pdf) gives worked examples for the standard binary format.
