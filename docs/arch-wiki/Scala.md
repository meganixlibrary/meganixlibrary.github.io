---
title: "Scala"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Scala"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 868554
updated: "2026-03-09"
---

# Scala

**Related articles**

- [Java](Java.md)
- [List of programming languages](List_of_programming_languages.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Scala_%28programming_language%29):

Scala is an object-functional programming and scripting language for general software applications. Scala has full support for functional programming (including currying, pattern matching, algebraic data types, lazy evaluation, tail recursion, immutability, etc.) and a very strong static type system. This allows programs written in Scala to be very concise and thus smaller in size than most general purpose programming languages. Many of Scala's design decisions were inspired by criticism over the shortcomings of Java.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [scala](https://aur.archlinux.org/packages/scala/) (AUR) package. Additionally you can install the packages [scala-docs](https://aur.archlinux.org/packages/scala-docs/) (AUR) and/or [scala-sources](https://aur.archlinux.org/packages/scala-sources/) (AUR) for further reference.

Since Scala runs on the [JVM](https://en.wikipedia.org/wiki/JVM) (Java Virtual Machine), you will need a fully functional [Java Runtime Environment](Java.md#installation) (JRE) in order to execute or compile your programs.

For scala3 (which is also known as [dotty](https://dotty.epfl.ch)), you can install [scala3](https://aur.archlinux.org/packages/scala3/) (AUR) or [scala-dotty](https://aur.archlinux.org/packages/scala-dotty/) (AUR). Note that scala3 is **incompatible** with scala 2.13 or older.

### Build tools

Most build tools are available:

- [sbt](https://archlinux.org/packages/?name=sbt)
- [mill](https://aur.archlinux.org/packages/mill/) (AUR)
- [maven](https://archlinux.org/packages/?name=maven)
- [gradle](https://archlinux.org/packages/?name=gradle)

### Scala CLI

As an alternative to using build tools or the compiler directly, you can use [Scala CLI](https://scala-cli.virtuslab.org/) for building and distributing your software.

Install the [scala-cli](https://aur.archlinux.org/packages/scala-cli/) (AUR) package.

## Usage and IDEs

> **This article or section needs expansion.** **Reason:** Redirect to IDE pages, a lot of IDEs provide scala as a plugin, so list how to install said plugin (Discuss in [Talk:Scala](https://wiki.archlinux.org/title/Talk:Scala))

Just as in other programming languages like [Python](Python.md), you can interact with an interpreter

```
$ scala

Welcome to Scala version 2.*.* (OpenJDK Server VM, Java 1.*.*).
Type in expressions to have them evaluated.
Type :help for more information.

scala>
```

as well as simply compile and run your programs from the command line.

```
$ scalac HelloWorld.scala
$ scala HelloWorld
```

Many different [IDEs](List_of_applications/Utilities/development.md#integrated-development-environments) such as [Eclipse](Eclipse.md) or [Netbeans](Netbeans.md) offer support for Scala. Alternatively, consider [scala-ide](https://aur.archlinux.org/packages/scala-ide/) (AUR) or [ammonite](https://archlinux.org/packages/?name=ammonite). You can also download an IDE that is optimized for Scala and also based on Eclipse directly from [the official Scala Website](https://scala-lang.org).

## See also

- [Scala Lang](https://scala-lang.org) - official website
- [Scala Tutorial](http://tutorials.jenkov.com/scala/index.html) - a series of small Scala tutorials
- [Learn X=Scala in Y minutes](https://learnxinyminutes.com/docs/scala/)
