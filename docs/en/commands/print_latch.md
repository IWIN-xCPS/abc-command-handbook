# `print_latch`

[简体中文](../../zh/commands/print_latch.md)

Inspect latches and their initial states. Compare the state boundary before and after sequential transformations.

![Two registers in bug.blif → Initial state qr = 00 → Read initial-state counts · Init0 counts registers initialized to zero. InitDC counts registers whose initial value is unspecified.](../figures/print_latch.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `plat`

## Quick start

```abc
read examples/flows/bug.blif
strash
print_latch
```

Example output

```text
Total latches =     2. Init0 = 2. Init1 = 0. InitDC = 0. Const data = 0.
```

## How it works

Here `Init0 = 2` means both state bits start at zero. For a nonzero `InitDC`, establish the policy for unspecified initial states.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
print_latch [-sh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggles printing SCCs of registers | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L96) · [`Abc_CommandPrintLatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L432)

Symbols in the handler · [`Abc_NtkPrintSccs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L437) · [`Abc_NtkPrintLatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L462)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
