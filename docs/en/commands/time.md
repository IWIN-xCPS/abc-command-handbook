# `time`

[简体中文](../../zh/commands/time.md)

Report elapsed time since the last timing call. Clear the timer immediately before the flow of interest.

![Reset timer → Run selected commands → Read elapse and total](../figures/time.svg)

## When to use

Check elapsed time around a step that seems slow.

## Quick start

```abc
time -c
read examples/pilot.blif
strash
time -p
```

Example output

```text
elapse: 0.049000 seconds, total: 0.050000 seconds
```

## How it works

Read `elapse` for the interval and `total` for accumulated time. Average repeated runs for short operations.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
time [-cph]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | clears the elapsed time without printing it | — |
| `-p` | prints elapsed and total time with six decimal places | — |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L95) · [`CmdCommandTime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L182)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
