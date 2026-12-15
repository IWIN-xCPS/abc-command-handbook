# `iso`

[简体中文](../../zh/commands/iso.md)

Compare sequential cones of influence and remove structurally isomorphic outputs to reduce the property count.

![Output cones → Find structural isomorphs → Drop duplicate properties](../figures/iso.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`addflop`](addflop.md)

## Quick start

```abc
read examples/pilot.blif
strash
addflop
iso
print_stats
```

Example output

```text
     0 finished...Reduced 3 outputs to 3 outputs.  Time =     0.00 sec
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

The message `Reduced 3 outputs to 3 outputs` means no duplicate target was removed. Unused registers may still be cleaned up internally.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
iso [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L117) · [`Abc_CommandIso`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1961)

Symbols in the handler · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2002) · [`Saig_ManIsoReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2003) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2004) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2006)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`addflop`](addflop.md) · [Glossary](../glossary.md)
