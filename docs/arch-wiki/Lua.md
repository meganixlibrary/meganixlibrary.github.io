---
title: "Lua"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lua"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 871745
updated: "2026-04-20"
---

# Lua

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

According to [lua.org](https://www.lua.org/about.html):

[Lua](https://en.wikipedia.org/wiki/Lua) is a powerful, efficient, lightweight, embeddable scripting language.

This makes Lua ideal for configuration and extensions of other programs, also because of its great interoperation with [C](C.md).

The basic Lua interpreter is less than 250K in size. As the official implementation is written in [ANSI C](https://en.wikipedia.org/wiki/ANSI_C) it is available for many platforms and architectures.

## Installation

There are multiple versions available:

- [lua](https://archlinux.org/packages/?name=lua) — Lua 5.5
- [lua54](https://archlinux.org/packages/?name=lua54) — Lua 5.4
- [lua53](https://archlinux.org/packages/?name=lua53) — Lua 5.3
- [lua52](https://archlinux.org/packages/?name=lua52) — Lua 5.2
- [lua51](https://archlinux.org/packages/?name=lua51) — Lua 5.1

## JIT compilation support

[Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) is a method of compiling source code at run-time, rather than before. [LuaJIT](https://luajit.org/) is a drop-in replacement for Lua 5.1. This version is best suited for higher performance constraints.

For JIT compilation support [install](Help/Reading.md#installation-of-packages) the [luajit](https://archlinux.org/packages/?name=luajit) package.

## Modules

The [LuaRocks](https://luarocks.org/) package manager is available as [luarocks](https://archlinux.org/packages/?name=luarocks).

Some modules are also available [in the official repositories](https://archlinux.org/packages/?&q=lua-).

## See also

- [Lua reference manuals](https://www.lua.org/manual/).
