# `@stitch`

[简体中文](../../zh/commands/sn-stitch.md)

Reconnect LOOP boundaries on the combinational proof graph while keeping state and macro cuts. Observable cycles prevent stitching.

![Proof graph → Rejoin LOOP cuts → Reject observable cycles](../figures/sn-stitch.svg)

## When to use

Before running the example · [`@read`](sn-read.md) → [`@blast`](sn-blast.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@blast -c -f
@stitch
```

## How it works

The pass uses the graph from `@blast -c -f` and reports the joined LOOP bits and remaining combinational interface size. Run `@blast` again before reinsertion to establish a fresh boundary.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@stitch
```

No short options are listed.

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1138) · [`Sn_CommandStitch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3872)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
