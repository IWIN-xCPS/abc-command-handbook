# `&funtrace`

[简体中文](../../zh/commands/gia-funtrace.md)

Locate local functions matching a hexadecimal truth table or import a target function set from an AIG file.

![Target truth table → Compare local functions → Locate matching cones · Only the 111 row is high for a three-input AND. Matching may also allow input or output polarity changes.](../figures/gia-funtrace.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&funtrace -K 3 80
```

Output files · `_npn_member_funcs_.data`

Example output

```text
Nodes with matching cuts: Vector has 9 entries: { 12 13 14 15 16 17 20 23 29 }
    0 : { 12 1 2 3 }
    1 : { 13 3 4 11 }
…
    8 : { 29 9 25 26 }
Dumped 8 NPN class member functions into file "_npn_member_funcs_.data".
```

## How it works

Hex `80` represents a three-input AND. Matching considers input permutations and input or output inversions, so `Nodes with matching cuts` can include implementations with different polarities.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
&funtrace [-CKBNM num] [-F file] [-ovh] {<truth> or <file.aig>}
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the number of cuts to compute at each node | 32 |
| `-K num` | the LUT size to use when &lt;file.aig> is given | 0 |
| `-B num` | the radix of booth partial products to detect | 0 |
| `-N num` | the number of functions to use when &lt;file.aig> or -F &lt;file> are used | 5 |
| `-M num` | the number of logic cones to use when &lt;file.aig> is given | 3 |
| `-F file` | the file name to store the NPN member functions | _npn_member_funcs_.data |
| `-o` | toggles using AIG output functions instead of frequent cut functions | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L173) · [`Abc_CommandAbc9FunTrace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5468)

Symbols in the handler · [`Dau_CollectNpnFunctions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5470) · [`Gia_ManMatchCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5471) · [`Abc_TruthDecRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5472) · [`Abc_TtStoreDump`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5473) · [`Dau_CollectBoothFunctions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5474)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
