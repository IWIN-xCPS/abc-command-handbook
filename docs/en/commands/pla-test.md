# `|test`

[简体中文](../../zh/commands/pla-test.md)

An experimental PLA command that currently leaves the cover unchanged.

## When to use

For a related task, see [`espresso`](espresso.md).

## Quick start

Use this example to see what the command returns.

```abc
|test -N 4
```

## How it works

The handler calls no cover modification routine. This run checks only that the entry returns and cannot measure optimization.

## Options

```text
|test [-N num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of variables | 4 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L64) · [`Abc_CommandTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L452)

[`espresso`](espresso.md) · [`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
