# `write_book`

[简体中文](../../zh/commands/write_book.md)

Export a network as a set of Bookshelf placement files. Even a single AND gate can cause the exporter to abort.

![Placement network → Try Bookshelf export → May abort even for one AND](../figures/write_book.svg)

## When to use

Use this entry to identify the shared filename prefix in a placement script. Save your design and inspect any export in a separate directory.

## Quick start

**For reading existing scripts.** `write_book floor` tries to write placement files with the prefix `floor`. Repeated exports of the same single-gate circuit produced both successful runs and assertion failures.

## How it works

The prefix `floor` produces six files with extensions `.aux`, `.nodes`, `.nets`, `.pl`, `.scl` and `.wts`. The `.aux` file names its companions. During placement, `Io_NtkOrderingPads` checks the number of ordered terminals and can abort on a mismatch.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the help massage | — |

## Pitfalls

A failed run can leave all six files behind. Check the exit status and compare the terminals in `.pl` with the declarations in `.nodes`. The `.wts` file can be empty even after a successful single-gate export.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L158) · [`IoCommandWriteBook`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2726) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBook.c#L723-L765)

Symbols in the handler · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2746)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
