---
title: "D"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/D"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 871661
updated: "2026-04-19"
---

# D

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

From [Wikipedia:D (programming language)](https://en.wikipedia.org/wiki/D_%28programming_language%29):

- it is an object-oriented, imperative, multi-paradigm system programming language,
- it is predominantly influenced by [C++](https://en.wikipedia.org/wiki/C%2B%2B), but it is not a variant of it,
- it also has been influenced by concepts used in [C#](https://en.wikipedia.org/wiki/C_Sharp_%28programming_language%29), [Eiffel](https://en.wikipedia.org/wiki/Eiffel_%28programming_language%29) and [Java](Java.md).

## Installation

> **This article or section needs expansion.** **Reason:** Add [ldc](https://archlinux.org/packages/?name=ldc) (based on [LLVM](LLVM.md)) and [gcc-d](https://archlinux.org/packages/?name=gcc-d) (the D frontend for GCC). (Discuss in [Talk:D](https://wiki.archlinux.org/title/Talk:D))

To program in D you will need two things—a D compiler and a library. The easiest way to get started fast is to install [dlang-dmd](https://archlinux.org/groups/x86_64/dlang-dmd/) package group. It will provide the official compiler [dmd](https://archlinux.org/packages/?name=dmd), the standard library [libphobos](https://archlinux.org/packages/?name=libphobos), and [dtools](https://archlinux.org/packages/?name=dtools)—a collection of small development tools.

## Testing the installation

To make sure that everything is installed and set up correctly, a simple "Hello World" program should suffice.

`hello.d`
```
import std.stdio;

void main() {
   string yourName = "archer";
   writefln("Hello %s!", yourName);
}
```

And run:

```
$ dmd hello.d
```

in the same directory as the file. You should then be able to execute the program with:

```
$ ./hello
```

You can also execute

```
$ dmd -run hello.d
```

which will simply compile and run without leaving any object files in the directory.

## Considerations

There are however possible choices regarding the compiler you choose. The reference implementation is [dmd](https://archlinux.org/packages/?name=dmd), but [gcc-d](https://archlinux.org/packages/?name=gcc-d) (D frontend for [GCC](GNU_Compiler_Collection.md)) and [ldc](https://archlinux.org/packages/?name=ldc) ([LLVM](LLVM.md) D Compiler) are also available.

As of April 2017 [dmd's backend is now FOSS](https://github.com/dlang/dmd/pull/6680) (Boost-licensed). All compilers share the same front-end code and thus have almost identical support for language features (assuming same front-end version).

## Useful libraries and bindings

- [DDT](https://code.google.com/p/ddt/) - Eclipse plugin for project and code management in D
- [Mono-D](https://github.com/aBothe/Mono-D) - [MonoDevelop](https://monodevelop.com/) addin for programming in D
- [QtD](https://github.com/MGWL/QtE5) - Qt bindings for D
- [GtkD](https://gtkd.org/) - An object oriented GTK wrapper for D
- [Derelict](https://github.com/aldacron/Derelict3) - Bindings for multimedia libraries, focused toward game development
- [Deimos](https://github.com/D-Programming-Deimos) - A project that houses a lot of bindings to different C libraries

## See also

- [Phobos GitHub repository](https://github.com/D-Programming-Language/phobos/)
- [The D Programming Language](https://dlang.org/) - The official home of D
- [Planet D](http://planet.dsource.org/) - A collection of blogs about D
- [D Wiki](https://wiki.dlang.org/)
- [Programming in D – Tutorial and Reference](https://ddili.org/ders/d.en/index.html)
