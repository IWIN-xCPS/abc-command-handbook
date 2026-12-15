# `tempor`

[简体中文](../../zh/commands/tempor.md)

Separate startup behavior from later sequential behavior to check the initialization prefix and remaining property separately.

![Startup behavior → Separate remaining property → Map trace back with -c](../figures/tempor.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
tempor -F 2
print_stats
```

Example output

```text
Using user-given frame number (2).
No output failed in 1 frames.  Time =     0.03 sec
Reached limit on the number of timeframes (2).
interlock                     : i/o =    3/    1  lat =    3  and =     11  lev =  4
```

## How it works

A witness for the decomposed graph follows its new timeline. Restore the original AIG while retaining the witness, then use `tempor -c` to translate it back to the original frames.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
tempor [-FTC <num>] [-bscvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | init logic timeframe count (0 = use leading length) | 0 |
| `-T <num>` | runtime limit in seconds for BMC (0=unused) | 300 |
| `-C <num>` | max number of SAT conflicts in BMC (0=unused) | 100000 |
| `-b` | toggle running BMC2 on the init frames | yes |
| `-s` | toggle using transient signals | no |
| `-c` | update the current CEX derived for a new AIG after "tempor" | — |
| `-v` | toggle printing verbose output | no |
| `-w` | toggle printing ternary state space | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L85) · [`Abc_CommandTempor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L282)

Symbols in the handler · [`Abc_NtkDarTemporCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L284) · [`Abc_NtkDarTempor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L285)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
