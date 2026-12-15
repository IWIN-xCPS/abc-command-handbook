# `read_aiger`

[简体中文](../../zh/commands/read_aiger.md)

Load an AND-inverter graph, its interface and registers from binary AIGER into the regular workspace.

![AIGER header → Read the five counts → Check variable numbering · The header of named.aig gives 10 inputs, 0 latches and 20 ANDs. The 3 outputs refer to existing signals, so M is 30.](../figures/read_aiger.svg)

## When to use

Load an existing `.aig` directly for logic optimization or sequential verification. The standard `abc.rc` alias is `ra`.

## Quick start

```abc
read examples/pilot.blif
strash
write_aiger -s named.aig
read_aiger named.aig
print_stats
cec examples/pilot.blif
```

Create a named file with [`write_aiger`](write_aiger.md) and read it back. The result has 10 inputs, 3 outputs, 20 ANDs and seven levels. [`cec`](cec.md) confirms equivalence after structural hashing.

```abc
read examples/flows/safe.blif
strash
write_aiger -s state.aig
read_aiger state.aig
print_stats
pdr
```

The sequential example reloads with `lat = 2` and `and = 3`. Run [`pdr`](pdr.md) directly. The verdict `Property proved.` means `bad` stays low from the specified initial state.

## How it works

### Read the header

The first line of a regular binary AIGER file is `aig M I L O A`. The fields `I,L,O,A` count inputs, latches, outputs and AND nodes. This reader requires the maximum variable index `M = I + L + A`. The first example has header `aig 30 10 0 3 20`. Outputs reference existing signals, so they add no variables.

Each edge uses a literal. Variable i has positive literal `2i` and negative literal `2i+1`. The reader decodes the input differences of AND gates, reconstructs nodes, then connects the registers and outputs. For example, 4 and 5 refer to opposite polarities of the same variable.

## Options

`read_aiger [-ch] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Path to binary AIGER. |
| `-c` | On | Check the loaded network. Specify once to disable. |
| `-h` | — | Print usage. |

## Pitfalls

- The header check accepts `aig` and ABC’s compact `aig2`. Renaming ASCII `aag` to `.aig` will still fail.
- This revision rejects justice or fairness liveness conditions. Constraint outputs have a separate warning. Distinguish them from bad outputs.
- The reader generates short names in the absence of symbols. Preserve symbols on export for name-based checks. A successful read replaces the network and clears verification status.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L123) · `io.c`
- [Entry point and status update](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L352-L394) · `io.c`
- [Header checks and property counts](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadAiger.c#L345-L421) · `ioReadAiger.c`
- [Graph decoding and initialization](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadAiger.c#L441-L556) · `ioReadAiger.c`
- [Symbols and default naming](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadAiger.c#L567-L646) · `ioReadAiger.c`

- [The AIGER And-Inverter Graph (AIG) Format](https://fmv.jku.at/papers/Biere-FMV-TR-07-1.pdf) explains the basic header, literal numbering and binary delta encoding.
