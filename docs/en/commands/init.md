# `init`

[简体中文](../../zh/commands/init.md)

Reset latch initialization uniformly or with a bit string whose length matches the latch count.

![Two latches → Apply -S 01 in latch order → q₀ = 0 and q₁ = 1 · The leftmost character initializes the first latch in the network order. Check register order before reusing a string.](../figures/init.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
init -S 01
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

The string `-S 01` initializes the first latch to 0 and the second to 1 in latch order. Other characters select unspecified initial values.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
init [-zordcnh] [-S <init_string>]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S str` | (optional) initial state | unused |
| `-z` | set zeros initial states | no |
| `-o` | set ones initial states | no |
| `-r` | set random initial states | no |
| `-d` | set don't-care initial states | no |
| `-c` | set failure current state from the CEX (and run "zero") | no |
| `-n` | set next state after failure from the CEX (and run "zero") | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L107) · [`Abc_CommandInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L583)

Symbols in the handler · [`Abc_LatchSetInit0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L656) · [`Abc_LatchSetInit1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L658) · [`Abc_LatchSetInitDc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L660) · [`Saig_ManReturnFailingState`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L690) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L708)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
