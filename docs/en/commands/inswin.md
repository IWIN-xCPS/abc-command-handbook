# `inswin`

[简体中文](../../zh/commands/inswin.md)

Insert an externally modified sequential window back into an AIG. Match the extraction center and radius.

![Modified window → Match center and radius → Splice into host AIG](../figures/inswin.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/flows/safe.blif
strash
inswin -N 4 -D 2 window.blif
```

## How it works

The reader inserts the window into a new network based on the current AIG. Structural changes to the host can invalidate old boundary connections.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
inswin [-ND <num>] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the ID of the object to use as the center | -1 |
| `-D num` | the "radius" of the window | 5 |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L127) · [`Abc_CommandInsWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3361)

Symbols in the handler · [`Abc_NtkDarInsWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3369) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3428) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3437)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
