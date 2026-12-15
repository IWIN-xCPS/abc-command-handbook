# `&b`

[简体中文](../../zh/commands/gia-b.md)

Rebalance logic trees in the GIA to reduce depth and look for shared subexpressions by default.

![How can three ANDs take only two levels? The inputs arrive together. On the right, a∧b and c∧d can start at the same time. This grouping preserves the four-input AND.](../figures/gia-b.svg)

## When to use

Try `&b` on a critical path with a long chain of ANDs. Compare `&b -d` when depth dominates. Use [`balance`](balance.md) on the ordinary network, or [`&dc2`](gia-dc2.md) to include local rewriting and refactoring.

## Quick start

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
&b
&ps -x
```

[`&ps`](gia-ps.md) shows 20 ANDs both times. Maximum depth falls from 7 to 5.

```abc
read examples/pilot.blif
strash
&get -n
&b -d
&ps -x
```

Delay-only balancing also gives 20 ANDs and 5 levels. There is no depth advantage to changing the default here.

## How it works

For four inputs arriving together, `((a·b)·c)·d` takes three levels and `(a·b)·(c·d)` takes two. Each uses three ANDs. Another output might already use `(a·b)·c`. Flattening across it can lose sharing and increase node count.

The default path queues reusable signal pairs, repeatedly extracts a high-priority common term and updates candidates before rebuilding the graph. The `-d` path recursively collects operations that can be reassociated and regroups them by arrival level. Adding `-s` stops collection at nodes used more than once.

## Options

`&b [-N n] [-daslvwh]`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-d` | off | Select recursive delay-only balancing. |
| `-s` | off | Restrict expansion through shared nodes with `-d`. |
| `-a` | off | Use a plain AND graph, skipping initial XOR and multiplexer recognition. |
| `-N` | unlimited | Nonnegative limit on common-term extraction iterations in the default path. |
| `-l` | off | Undocumented. Parsed but passed to neither balancer. |
| `-v` | off | Request verbose output. |
| `-w` | off | Print additional common-term details on the default path. |
| `-h` | — | Print usage. |

## Pitfalls

- The help describes `-N` as a fanout bound. It limits extraction iterations. `-N 0` skips that loop while still rebuilding the graph.
- This replaces the GIA imported by [`&get`](gia-get.md). For LUT depth, compare mapped levels after [`&if`](gia-if.md).

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L130) · [`Abc_CommandAbc9Balance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2520-L2593)
- [`Gia_ManAreaBalanceStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L1135-L1214) Prepare the default path.
- [`Dam_ManAreaBalanceStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L1063-L1104) Build and extract prioritized pairs.
- [`Gia_ManBalance_rec / Gia_ManBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L364-L477) Rebuild logic trees by level.
- [`Gia_ManSuperCollectAnd_rec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L151-L181) Check the stopping condition at shared nodes.
