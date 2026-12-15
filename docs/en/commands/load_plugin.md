# `load_plugin`

[简体中文](../../zh/commands/load_plugin.md)

Query a trusted external plugin and register its commands under a chosen section.

![External plugin → Query command names → Register under one group](../figures/load_plugin.svg)

## When to use

Loading executes the plugin program.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
load_plugin tools/plugin Demo
```

## How it works

The plugin must respond to `-abc -list-commands`. This interface needs an executable that can report a command list.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
load_plugin [-pvh] <plugin_dir\binary_name> <section_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | enable verbose output | no |
| `-p` | toggle searching the command in PATH | no |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L130) · [`Cmd_CommandAbcLoadPlugIn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L634)

Symbols in the handler · [`Util_SignalTmpFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L685) · [`Util_SignalSystem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L710) · [`Cmd_CommandAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L734) · [`Util_SignalTmpFileRemove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L751)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
