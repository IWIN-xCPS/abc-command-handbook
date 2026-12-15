# `test`

[简体中文](../../zh/commands/test.md)

A placeholder for trying internal algorithms during development.

## When to use

For a related task, see [`help`](help.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

Even with `-K` and `-C`, the handler only stores the limits in local variables. A return code of 0 certifies no circuit property.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of cuts | 1 |
| `-K num` | the max number of leaves | 4 |
| `-D num` | the max number of divisors | 2 |
| `-N num` | the max number of node inputs | 3 |
| `-M num` | the max number of ones in the vector | 0 |
| `-a` | **No effect.** Does not switch algorithms. | — |
| `-o` | **No effect.** Does not change the processing order. | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-w` | **No effect.** Does not add diagnostic output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L78) · [`Abc_CommandTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1045)

Symbols in the handler · [`Gia_Gen2CodeTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1047) · [`Dau_NetworkEnumTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1048)

[`help`](help.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
