# `&mprove`

[简体中文](../../zh/commands/gia-mprove.md)

Schedule several engines across sequential properties and keep per-output status and counterexamples. A timeout on one output need not leave others undecided.

![Sequential properties → Schedule proof engines → Status per output](../figures/gia-mprove.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read properties.aig
&mprove -T 5
```

## How it works

The overall budget `-T` is in seconds, while `-H` limits each output in milliseconds. For example, `-T 5 -H 500` gives each output half a second.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&mprove [-TLMGH num] [-sdvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T num` | approximate global runtime limit in seconds | 30 |
| `-L num` | approximate local runtime limit in seconds | 2 |
| `-M num` | percentage of local runtime limit increase | 100 |
| `-G num` | approximate gap runtime limit in seconds | 0 |
| `-H num` | timeout per output in milliseconds | 0 |
| `-s` | toggle using combinational synthesis | no |
| `-d` | toggle dumping invariant into a file | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing additional verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L135) · [`Abc_CommandAbc9MultiProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4042)

Symbols in the handler · [`Gia_ManMultiProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4044)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
