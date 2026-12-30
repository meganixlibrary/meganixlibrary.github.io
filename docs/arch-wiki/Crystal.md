---
title: "Crystal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Crystal"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 871716
updated: "2026-04-20"
---

# Crystal

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

[Crystal](https://en.wikipedia.org/wiki/Crystal_%28programming_language%29) is a statically typed, compiled programming language with [Ruby](Ruby.md) inspired syntax and global type inference.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [crystal](https://archlinux.org/packages/?name=crystal) package.

Install the [shards](https://archlinux.org/packages/?name=shards) package for the *shards* dependency manager.

## Usage

To compile and run a Crystal program:

```
$ crystal hello_world.cr
```

To compile a Crystal program to a binary:

```
$ crystal build hello_world.cr
```

To compile an optimized binary:

```
$ crystal build --release hello_world.cr
```

For more options see:

```
$ crystal help
```

## See also

- [The official website](https://crystal-lang.org)
- [The official documentation](https://crystal-lang.org/docs/)
- [The standard library reference](https://crystal-lang.org/api/)
- [The official GitHub repository](https://github.com/crystal-lang/crystal)
- [Online code evaluation](https://play.crystal-lang.org/#/cr)
- [#crystal-lang IRC channel](ircs://irc.libera.chat/crystal-lang)
