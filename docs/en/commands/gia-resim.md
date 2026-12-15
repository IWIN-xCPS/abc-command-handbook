# `&resim`

[简体中文](../../zh/commands/gia-resim.md)

Replay a counterexample to refine candidate sequential equivalences. Check that both the candidate data and a counterexample exist first, since this revision can crash without a trace.

![Saved counterexample → Replay on signal classes → Split diverging candidates](../figures/gia-resim.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md) → [`&int2`](gia-int2.md) → [`print_status`](print_status.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&int2 -T 2
print_status
&resim -v -F 4
```

Example output

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
IMC2: Property disproved.  Time =     0.00 sec
…
cst =       0  cls =      0  lit =       0  unused =       4  proof =     0
Time =     0.00 sec
```

## How it works

The `-F 4` option adds four frames after the trace. If `print_status` confirms a counterexample ending at frame 2, replay starts at frame 0 and covers 3 + 4 = 7 frames.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
&resim [-F num] [-mvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of additinal frames to simulate | 100 |
| `-m` | toggle miter vs. any circuit | circuit |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L114) · [`Abc_CommandAbc9Resim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2520)

Symbols in the handler · [`Cec_ManSimSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2524) · [`Cec_ManSeqResimulateCounter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2558)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [`&int2`](gia-int2.md) · [`print_status`](print_status.md) · [Glossary](../glossary.md)
