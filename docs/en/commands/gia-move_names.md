# `&move_names`

[简体中文](../../zh/commands/gia-move_names.md)

Copy combinational port names by position from the ordinary network to the GIA. Counts are checked, so verify the ordering separately.

![Ordinary ABC port names → Match ports by position → GIA port names](../figures/gia-move_names.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&move_names
&put
print_io
```

Example output

```text
Primary inputs (10):  0=a 1=b 2=c 3=d 4=e 5=f 6=g 7=h 8=k 9=sel
Primary outputs (3): 0=match 1=mux 2=parity
Latches (0):
```

## How it works

The example restores `0=match`, `1=mux` and `2=parity`. If the last two outputs were swapped earlier, this same name list could label both functions incorrectly.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&move_names [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-n` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L84) · [`Abc_CommandAbc9MoveNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1245)

Symbols in the handler · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1270) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1275) · [`Abc_NtkCollectCiNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1282) · [`Abc_NtkCollectCoNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1283)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
