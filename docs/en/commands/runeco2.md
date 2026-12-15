# `runeco2`

[简体中文](../../zh/commands/runeco2.md)

Generate and formally verify a combinational ECO patch.

![Implementation vs. spec → Build combinational patch → Verify patched logic](../figures/runeco2.svg)

## When to use

Choose separate output files for the patch module and repaired implementation.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
runeco2 -T 30 -p patch.v -o repaired.v impl.v spec.v
```

## How it works

Without a weights file all nets are eligible at unit cost. If the patch can tap only primary inputs, use `-i` to restrict the available signals.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
runeco2 [-T num] [-S num] [-R num] [-p file] [-o file] [-imvh] <implementation> <specification> [weights]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | Help entry · time limit in seconds (0 = unlimited) | 0 |
| `-S <num>` | Help entry · deterministic sampling seed | 1 |
| `-R <num>` | Help entry · maximum target order and sampling trials | 1 |
| `-p <file>` | Help entry · patch module | patch.v |
| `-o <file>` | Help entry · rectified implementation | out.v |
| `-i` | Help entry · toggle using only primary-input taps | no |
| `-m` | Help entry · toggle always using a patch module instance | no |
| `-v` | Help entry · toggle printing refinement details | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L101) · [`Acb_CommandRunEco2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/acb/acbEco2.cpp#L2176)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
