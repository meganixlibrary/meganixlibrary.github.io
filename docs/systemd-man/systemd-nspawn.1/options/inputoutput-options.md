---
title: "systemd-nspawn(1): Options: Input/Output Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Input/Output%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Input/Output Options

## `--console=MODE`

Configures how to set up standard input, output and error output for the container payload, as well as the `/dev/console` device for the container. Takes one of `interactive`, `read-only`, `passive`, `pipe` or `autopipe`. If `interactive`, a pseudo-TTY is allocated and made available as `/dev/console` in the container. It is then bi-directionally connected to the standard input and output passed to `systemd-nspawn`. `read-only` is similar but only the output of the container is propagated and no input from the caller is read. If `passive`, a pseudo TTY is allocated, but it is not connected anywhere. In `pipe` mode no pseudo TTY is allocated, but the standard input, output and error output file descriptors passed to `systemd-nspawn` are passed on — as they are — to the container payload, see the following paragraph. Finally, `autopipe` mode operates like `interactive` when `systemd-nspawn` is invoked on a terminal, and like `pipe` otherwise. Defaults to `interactive` if `systemd-nspawn` is invoked from a terminal, and `read-only` otherwise.

In `pipe` mode, `/dev/console` will not exist in the container. This means that the container payload generally cannot be a full init system as init systems tend to require `/dev/console` to be available. On the other hand, in this mode container invocations can be used within shell pipelines. This is because intermediary pseudo TTYs do not permit independent bidirectional propagation of the end-of-file (EOF) condition, which is necessary for shell pipelines to work correctly. *Note that the `pipe` mode should be used carefully*, as passing arbitrary file descriptors to less trusted container payloads might open up unwanted interfaces for access by the container payload. For example, if a passed file descriptor refers to a TTY of some form, APIs such as `TIOCSTI` may be used to synthesize input that might be used for escaping the container. Hence `pipe` mode should only be used if the payload is sufficiently trusted or when the standard input/output/error output file descriptors are known safe, for example pipes.

Added in version 242.

## `--pipe`, `-P`

Equivalent to `--console=pipe`.

Added in version 242.

## `--background=COLOR`

Change the terminal background color to the specified ANSI color as long as the container runs. The color specified should be an ANSI X3.64 SGR background color, i.e. strings such as `40`, `41`, …, `47`, `48;2;…`, `48;5;…`. See [ANSI Escape Code (Wikipedia)](https://en.wikipedia.org/wiki/ANSI_escape_code#SGR_(Select_Graphic_Rendition)_parameters) for details. Assign an empty string to disable any coloring.

Added in version 256.
