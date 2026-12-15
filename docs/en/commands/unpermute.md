# `unpermute`

[简体中文](../../zh/commands/unpermute.md)

Restore input, output and register order from before the last permutation for positional comparison with the original.

![Shuffled ports and registers → Apply stored inverse → Restore positional alignment](../figures/unpermute.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`permute`](permute.md)

## Quick start

```abc
read examples/pilot.blif
strash
permute -S 3
unpermute
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

Restoration uses the inverse permutation stored on the network. The message `Initial permutation is not available` means the order was left unchanged even if node counts match.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
unpermute [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L148) · [`Abc_CommandUnpermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3184)

Symbols in the handler · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3205) · [`Abc_NtkUnpermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3211)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [`permute`](permute.md) · [Glossary](../glossary.md)
