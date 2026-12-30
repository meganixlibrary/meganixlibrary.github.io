---
title: "Elixir"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Elixir"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 871735
updated: "2026-04-20"
---

# Elixir

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

[Elixir](https://en.wikipedia.org/wiki/Elixir_%28programming_language%29) is a dynamic, functional language designed for building scalable and maintainable applications. It leverages the [Erlang](Erlang.md) virtual machine ([BEAM](https://en.wikipedia.org/wiki/BEAM_%28Erlang_virtual_machine%29)), known for running low-latency, distributed and fault-tolerant systems, while also being successfully used in web development and the embedded software domain.

## Installation

### Single version

[Install](Help/Reading.md#installation-of-packages) the [elixir](https://archlinux.org/packages/?name=elixir) package. It includes [Erlang](Erlang.md), which is needed to run Elixir. The [Mix](https://hexdocs.pm/mix/Mix.html) package manager comes pre-installed with Elixir.

### Multiple versions

If you want to run multiple versions of Elixir and/or Erlang, these tools help with installing and managing multiple Elixir/Erlang versions:

- [asdf](https://github.com/asdf-vm/asdf) — Elixir and Erlang,
- [exenv](https://github.com/mururu/exenv) — Elixir only,
- [kerl](https://github.com/kerl/kerl) — Erlang only,
- [kiex](https://github.com/taylor/kiex) — Elixir only.

## Configuration

Be sure to have Elixir's bin path in your `PATH` [environment variable](Environment_variables.md) to ease development.

- Single version
  `/usr/bin`

- Multiple versions
  Please refer to the tool you used to install Elixir

In both cases, you need to find your [shell profile file](https://unix.stackexchange.com/questions/117467/how-to-permanently-set-environmental-variables/117470#117470), and then add to the end of this file the following line reflecting the path to your Elixir installation:

```
 export PATH="$PATH:/path/to/elixir/bin"
```

## See also

- [Gleam](https://en.wikipedia.org/wiki/Gleam_%28programming_language%29)
