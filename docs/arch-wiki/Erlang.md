---
title: "Erlang"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Erlang"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 871732
updated: "2026-04-20"
---

# Erlang

**Related articles**

- [Elixir](Elixir.md)
- [List of programming languages](List_of_programming_languages.md)

[Erlang](https://www.erlang.org/) is a programming language with the specific qualities of immutable data and distributed computing.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [erlang](https://archlinux.org/packages/?name=erlang) package.

## Usage

For further documentation you can read Erlang's [docs](https://erlang.org/doc/getting_started/intro.html).

To activate the console, run:

```
$ erl
```

Commands can be entered like this:

```
Erlang/OTP 22 [erts-10.7.2] [source] [64-bit] [smp:4:4] [ds:4:4:10] [async-threads:1] [hipe]
Eshell V10.7.2  (abort with ^G)
1> 1 + 2 .
3
2> (2 + 3) * 4 / 5 .
4.0
3>
```

## Tips and tricks

### Emacs mode

To set up the included [Emacs](Emacs.md) mode, `erlang-mode`, follow the [documentation](https://erlang.org/doc/apps/tools/erlang_mode_chapter.html#setup-on-unix) (the OTP path is `/usr/lib/erlang`).

## See also

- [Gleam](https://en.wikipedia.org/wiki/Gleam_%28programming_language%29)
