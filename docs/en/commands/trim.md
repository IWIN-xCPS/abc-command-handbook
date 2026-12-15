# `trim`

[简体中文](../../zh/commands/trim.md)

Remove constant outputs and unused inputs. Port counts and indices can change after trimming.

![Start with ten inputs → Make match constant → Trim redundant ports · In this example trim removes the constant output. All ten inputs still feed mux or parity, so the input count stays at ten.](../figures/trim.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`zeropo`](zeropo.md)

## Quick start

```abc
read examples/pilot.blif
strash
zeropo -N 0
trim
print_stats
```

Example output

```text
pilot                         : i/o =   10/    2  lat =    0  and =     14  lev =  5
```

## How it works

The example ties output 0 low before trimming. The final `i/o = 10/2` shows that one output disappeared and all ten inputs still feed the remaining pair.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
trim [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L134) · [`Abc_CommandTrim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2121)

Symbols in the handler · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2150) · [`Gia_ManFromAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2151) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2152) · [`Gia_ManDupTrimmed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2154) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2157)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [`zeropo`](zeropo.md) · [Glossary](../glossary.md)
