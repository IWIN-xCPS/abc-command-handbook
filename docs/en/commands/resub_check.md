# `resub_check`

[简体中文](../../zh/commands/resub_check.md)

Check a proposed solution against a resubstitution instance.

![Instance + proposed solution → Check resubstitution → Accept or reject solution](../figures/resub_check.svg)

## When to use

A problem name ending in `pla` selects the PLA-specific checker.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
resub_check problem.resub solution.sol
```

## How it works

In the ordinary path, omitting the solution file replaces the final `.resub` with `.sol`. The PLA path uses the embedded solution and ignores a second file.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
resub_check [-vh] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L76) · [`Abc_CommandResubCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1018)

Symbols in the handler · [`Res6_ManResubCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1020) · [`Res6_ManResubCheckPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1021)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
