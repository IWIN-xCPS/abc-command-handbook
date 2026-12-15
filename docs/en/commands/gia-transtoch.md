# `&transtoch`

[简体中文](../../zh/commands/gia-transtoch.md)

Try different starting points in the search for a smaller combinational circuit.

## When to use

For a related task, see [`&transtoch2`](gia-transtoch2.md).

## Quick start

This command can stop ABC. Save your design and avoid trying it in your current session.

## How it works

Each search depends on a new graph from `&transduction`. The process can stop if no graph is produced. See the time-limited example in `&transtoch2`.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | number of restarts | 0 |
| `-M num` | number of hops (if; mfs2; strash) | 10 |
| `-R num` | random seed | 0 |
| `-P num` | number of threads | 1 |
| `-V num` | verbosity level | 1 |
| `-m` | toggles using MSPF instead of CSPF | yes |
| `-g` | toggles using ResubShared | yes |
| `-r` | toggles resetting hop count when new minimum is found | yes |
| `-z` | toggles using "drf -z" instead of "if;mfs2;st" for hop | no |
| `-f` | toggles using "drf -z" instead of "&dc2" for ite | no |
| `-t` | toggles using truth table instead of BDD | no |
| `-s` | toggles starting from the smallest starting point | no |
| `-o` | toggles starting from the given AIG | no |
| `-n` | toggles printing with a new line | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L144) · [`Abc_CommandAbc9TranStoch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3558) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaTranStoch.c#L155)

Symbols in the handler · [`Gia_ManTranStoch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3560) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3664)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [Glossary](../glossary.md)
