---
title: "GNU Compiler Collection"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNU_Compiler_Collection"
license: "GFDL-1.3-or-later"
aliases: ["GCC"]
categories: ["Development", "GNU"]
revision: 878179
updated: "2026-06-06"
---

# GNU Compiler Collection

**Related articles**

- [C](C.md)
- [LLVM](LLVM.md)

The [GNU Compiler Collection](https://en.wikipedia.org/wiki/GNU_Compiler_Collection) (**GCC**) is part of the [GNU toolchain](GNU.md#toolchain) and includes front ends for [C](C.md) and [C++](C.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gcc](https://archlinux.org/packages/?name=gcc) package.

Other available front-ends are:

- [gcc-ada](https://archlinux.org/packages/?name=gcc-ada) for [Ada](Ada.md)
- [gcc-gcobol](https://archlinux.org/packages/?name=gcc-gcobol) for [Cobol](https://en.wikipedia.org/wiki/Cobol)
- [gcc-d](https://archlinux.org/packages/?name=gcc-d) for [D](D.md)
- [gcc-fortran](https://archlinux.org/packages/?name=gcc-fortran) for [Fortran](Fortran.md)
- [gcc-go](https://archlinux.org/packages/?name=gcc-go) for [Go](Go.md)
- [gcc-m2](https://archlinux.org/packages/?name=gcc-m2) for [Modula-2](https://en.wikipedia.org/wiki/Modula-2)
- [gcc-objc](https://archlinux.org/packages/?name=gcc-objc) for [Objective-C](https://en.wikipedia.org/wiki/Objective-C)
- [gcc-rust](https://archlinux.org/packages/?name=gcc-rust) for [Rust](Rust.md)

### Old versions

Old versions of GCC may be useful for historical curiosity, old projects that cannot be compiled on the current versions, or for testing the compatibility of projects:

- GCC 14: [gcc14](https://aur.archlinux.org/packages/gcc14/) (AUR)
- GCC 13: [gcc13](https://aur.archlinux.org/packages/gcc13/) (AUR)
- GCC 12: [gcc12](https://aur.archlinux.org/packages/gcc12/) (AUR)
- GCC 11: [gcc11](https://aur.archlinux.org/packages/gcc11/) (AUR)
- GCC 10: [gcc10](https://aur.archlinux.org/packages/gcc10/) (AUR)
- GCC 9: [gcc9](https://aur.archlinux.org/packages/gcc9/) (AUR)
- GCC 8: [gcc8](https://aur.archlinux.org/packages/gcc8/) (AUR)
- GCC 7: [gcc7](https://aur.archlinux.org/packages/gcc7/) (AUR)
- GCC 6: [gcc6](https://aur.archlinux.org/packages/gcc6/) (AUR)
- GCC 5: [gcc5](https://aur.archlinux.org/packages/gcc5/) (AUR)
- GCC 4.9: [gcc49](https://aur.archlinux.org/packages/gcc49/) (AUR)
- GCC 4.8: [gcc48](https://aur.archlinux.org/packages/gcc48/) (AUR)
- GCC 4.7: [gcc47](https://aur.archlinux.org/packages/gcc47/) (AUR)
- GCC 4.6: [gcc46](https://aur.archlinux.org/packages/gcc46/) (AUR)
- GCC 4.5: [gcc45](https://aur.archlinux.org/packages/gcc45/) (AUR)
- GCC 4.4: [gcc44](https://aur.archlinux.org/packages/gcc44/) (AUR)
- GCC 4.3: [gcc43](https://aur.archlinux.org/packages/gcc43/) (AUR)

Other front-ends for old versions of GCC may be found on the official repositories and the AUR by searching for `gcc<version_without_period>`, e.g. searching for `gcc9` for GCC 9 front-ends.

> **Tip:** Use the `CC` (for C)[\[1\]](https://cmake.org/cmake/help/latest/envvar/CC.html) and `CXX` (for C++)[\[2\]](https://cmake.org/cmake/help/latest/envvar/CXX.html) [environment variables](Environment_variables.md) to specify which version of GCC will be used with e.g make or cmake. For example:
> ```
> $ export CC=gcc-12 CXX=g++-12
> ```

## See also

- [Info manual](https://gcc.gnu.org/onlinedocs/gcc/)
- [Official website](https://gcc.gnu.org/)
- [gcc(1)](https://man.archlinux.org/man/gcc.1)
