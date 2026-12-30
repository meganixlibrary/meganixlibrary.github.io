---
title: "Tectonic"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Tectonic"
license: "GFDL-1.3-or-later"
categories: ["TeX"]
revision: 823619
updated: "2024-12-22"
---

# Tectonic

**Related articles**

- [TeX Live](TeX_Live.md)

[Tectonic](https://tectonic-typesetting.github.io/) is a [TeX](https://en.wikipedia.org/wiki/TeX) distribution based on the [XeTeX](https://en.wikipedia.org/wiki/XeTeX) TeX engine.

It downloads the TeX software packages that are required to compile a document on-demand, powered by the [TeX Live](TeX_Live.md) TeX distribution. An advantage of Tectonic is that it, unlike traditional TeX tools, avoids cluttering the working directory with unnecessary files while compiling the document.

However, the XeTeX engine, that Tectonic is based on, is not maintained and may have compatibility problems and missing features compared to other engines like [pdfTeX](https://en.wikipedia.org/wiki/pdfTeX) or [LuaTeX](https://en.wikipedia.org/wiki/LuaTeX) (both available through a standard TeX Live installation).

## Installation

The tectonic engine can be installed with the [tectonic](https://archlinux.org/packages/?name=tectonic) package.

## Usage

Basic tectonic usage is made with

```
$ tectonic main.tex
```

which will compile it into a fully-processed pdf, with only one run of the command.

While compiling, tectonic will automatically download the necessary LaTeX packages, with no need for configuration.

### V2 interface

The newer interface, accessible with the `-X` flag, has more features compared to the default command-line interface. More information about it can be read in the official [Tectonic Book](https://tectonic-typesetting.github.io/book/).

## See also

- [Tectonic Website](https://tectonic-typesetting.github.io)
- [Tectonic Book](https://tectonic-typesetting.github.io/book/)
