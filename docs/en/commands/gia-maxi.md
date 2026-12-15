# `&maxi`

[简体中文](../../zh/commands/gia-maxi.md)

Continue a multi-frame experiment from the current register-initialization classes and replace them with the new classification.

![Saved initial classes → Extend across frames → Updated register classes](../figures/gia-maxi.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&inse`](gia-inse.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&inse -F 3 -W 1
&maxi -F 3 -W 1
```

Example output

```text
After 3 frames, found a sequence to produce 0 x-values (out of 2).  Total runtime =     0.00 sec
The problem is SAT after 0 iterations.  Total runtime =     0.03 sec
```

## How it works

The computation receives the frame count from `-F` and the timeout from `-T`. This version accepts `-W` and `-s` but drops both before that step.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&maxi [-FWT num] [-svh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes | 5 |
| `-W num` | Accept a word count. This revision of `Gia_ManMaxiTest` does not use the value | 1000 |
| `-T num` | approximate global runtime limit in seconds | 0 |
| `-s` | Toggle the ternary simulation flag. This revision does not use the flag in the backend | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L122) · [`Abc_CommandAbc9Maxi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3367)

Symbols in the handler · [`Gia_ManMaxiTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3369)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&inse`](gia-inse.md) · [Glossary](../glossary.md)
