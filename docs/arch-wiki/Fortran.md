---
title: "Fortran"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Fortran"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 868492
updated: "2026-03-09"
---

# Fortran

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

[Fortran](https://en.wikipedia.org/wiki/Fortran) is a general-purpose, compiled imperative programming language that is especially suited to numeric computation and scientific computing.

From the [Fortran Community (fortran-lang)](https://fortran-lang.org/) site:

Fortran is mature and under active development. The latest revision of the language is Fortran 2023. There are over a dozen open source and proprietary Fortran compilers. Further, open source projects like the Standard Library and the Fortran Package Manager are under active development.

## Compilers

The [gcc-fortran](https://archlinux.org/packages/?name=gcc-fortran) package enables the Fortran front-end for [GCC](GNU_Compiler_Collection.md).

Other Fortran compilers available for Arch Linux include

- **lfortran** — Modern interactive Fortran compiler built on top of LLVM
  <https://lfortran.org> || [lfortran](https://aur.archlinux.org/packages/lfortran/) (AUR)

- **(LLVM) Flang** — New LLVM front-end for Fortran 2018 implemented in modern C++
  <https://flang.llvm.org/> || [flang](https://aur.archlinux.org/packages/flang/) (AUR)

- **Flang (classic)** — Out-of-tree Fortran compiler targeting LLVM (to be replaced by the new Flang in the future)
  <https://github.com/flang-compiler/flang> || [flang-classic](https://aur.archlinux.org/packages/flang-classic/) (AUR)

See also [fortran-lang](https://fortran-lang.org/compilers/) for a list of open-source and commercial compilers. Check your compiler documentation to verify which [standards](https://fortranwiki.org/fortran/show/Standards) it conforms to and what language extensions it provides.

## Additional packages

- **Fortran Standard Library** — Aims to provide a community driven and agreed upon de facto "standard" library for Fortran (currently in alpha)
  <https://stdlib.fortran-lang.org/> || [fortran_stdlib](https://aur.archlinux.org/packages/fortran_stdlib/) (AUR)

- **Fortran Package Manager** — Package manager and build system for Fortran (currently in alpha)
  <https://fpm.fortran-lang.org/> || [fortran-fpm](https://aur.archlinux.org/packages/fortran-fpm/) (AUR) [fortran-fpm-bin](https://aur.archlinux.org/packages/fortran-fpm-bin/) (AUR)

- **fortls** — Fortran Language Server
  <https://fortls.fortran-lang.org/> || [fortls](https://aur.archlinux.org/packages/fortls/) (AUR)

- **FORD** — Generates documentation from code comments.
  <https://github.com/Fortran-FOSS-Programmers/ford> || [ford](https://aur.archlinux.org/packages/ford/) (AUR)

- **f2c** — Fortran to C code translator
  <https://www.netlib.org/f2c/> || [f2c](https://aur.archlinux.org/packages/f2c/) (AUR)

See also [the fortran-lang package index](https://fortran-lang.org/packages/).

## See also

- [FortranCon2021/Fortran-lang: The State of Fortran (YouTube)](https://www.youtube.com/watch?v=EgkQdqJIJU0)
- [fortran-lang resources for learning modern Fortran](https://fortran-lang.org/learn/)
- [The Fortran Wiki](https://fortranwiki.org/)
- The [J3 (US)](https://j3-fortran.org/) and [WG5 (international)](https://wg5-fortran.org/) Fortran Standards committees.
