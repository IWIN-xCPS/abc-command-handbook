# `&gprove`

[简体中文](../../zh/commands/gia-gprove.md)

Run a verification command per group of property outputs. This build can exit abnormally when a group yields a counterexample, so the example uses a safe circuit.

![Property outputs → Group by property → Verify one group at a time · A group with a counterexample can cause this build to exit unexpectedly.](../figures/gia-gprove.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&gprove -G 1 -S &bmc
```

Example output

```text
RUNNING MultiProve: Group size = 1. Command line = "&bmc".
GROUP    0 :    0 <= PoId <    1 : SUMMARY:  Properties =      1. UNSAT =      0. SAT =      0. UNDEC =      1.
Command time =     0.00 sec
Total time   =     0.00 sec
```

## How it works

Here `UNDEC = 1` means the sole property remains unresolved. Larger groups need a vector of per-output statuses, and this build documents support only for `bmc3` and `pdr`.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&gprove [-GS num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-G num` | the size of one group | 1 |
| `-S str` | the command line to be executed for each group | none |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L134) · [`Abc_CommandAbc9GroupProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3967)

Symbols in the handler · [`Gia_ManGroupProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3969)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
