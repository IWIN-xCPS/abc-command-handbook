# `&store`

[简体中文](../../zh/commands/gia-store.md)

Collect distinct AIG structures in the session and inspect store statistics. Clearing the store discards the collected structures.

![Alternative AIGs → Store distinct structures → Read session store counts](../figures/gia-store.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&store
&store -p
```

Example output

```text
Distribution of 1 stored items by reference count (<ref_count>=<num_items>): 1=1 ALL=1
```

## How it works

Here `1=1` means one stored item has a reference count of one. `ALL` gives the total.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&store [-cpvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle cleaning the store | no |
| `-p` | toggle printing the store statistics | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L126) · [`Abc_CommandAbc9Store`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3562)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
