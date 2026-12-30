---
title: "C"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/C"
license: "GFDL-1.3-or-later"
aliases: ["C++"]
categories: ["Programming languages", "Lists of software"]
revision: 884202
updated: "2026-09-02"
---

# C

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

The Linux [kernel](Kernel.md) and the [GNU](GNU.md) userland are written primarily in [C](https://en.wikipedia.org/wiki/C_%28programming_language%29).

[Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) uses the [GNU C Library](https://en.wikipedia.org/wiki/GNU_C_Library) ([glibc](https://archlinux.org/packages/?name=glibc)) as the C standard library; it is a dependency of the [base](https://archlinux.org/packages/?name=base) [meta package](https://wiki.archlinux.org/title/Meta_package_and_package_group#Difference_between_meta_package_and_package_group).

You can use the [GNU toolchain](GNU.md#toolchain) or the [LLVM toolchain](LLVM.md#toolchain) to develop software in C, [C++](https://en.wikipedia.org/wiki/C%2B%2B) or [Objective-C](https://en.wikipedia.org/wiki/Objective-C).

## Useful tools

Also see [List of applications/Utilities#Debuggers](List_of_applications/Utilities/development.md#debuggers).

- **[distcc](Distcc.md)** — Distributed compiling GCC front-end.
  <https://github.com/distcc/distcc> || [distcc](https://archlinux.org/packages/?name=distcc)

- **rr** — Lightweight recording and deterministic debugging tool for C/C++, uses [GDB](Debugging.md#gdb).
  <https://rr-project.org/> || [rr](https://aur.archlinux.org/packages/rr/) (AUR)

### Static code analyzers

- **[Cppcheck](https://en.wikipedia.org/wiki/Cppcheck)** — A tool for static C/C++ code analysis.
  <https://cppcheck.sourceforge.net/> || [cppcheck](https://archlinux.org/packages/?name=cppcheck)

- [Clang](Clang.md) has the *scan-build* static analyzer.
- **[Splint](https://en.wikipedia.org/wiki/Splint_%28programming_tool%29)** — A tool for statically checking C programs for security vulnerabilities and coding mistakes.
  <https://repo.or.cz/splint-patched.git> || [splint](https://archlinux.org/packages/?name=splint)

- **ikos** — Static analyzer for C and C++ developed by NASA
  <https://github.com/NASA-SW-VnV/ikos> || [ikos](https://aur.archlinux.org/packages/ikos/) (AUR)

## Alternative compilers

- **[TCC](https://en.wikipedia.org/wiki/Tiny_C_Compiler)** — Tiny C Compiler, claims to be faster than GCC.
  <https://bellard.org/tcc/> || [tcc](https://archlinux.org/packages/?name=tcc)

- **[ACK](https://en.wikipedia.org/wiki/Amsterdam_Compiler_Kit)** — Amsterdam Compiler Kit.
  <https://tack.sourceforge.net/> || [ack-git](https://aur.archlinux.org/packages/ack-git/) (AUR)

- **[SDCC](https://en.wikipedia.org/wiki/Small_Device_C_Compiler)** — Retargettable ANSI C compiler.
  <https://sdcc.sourceforge.net/> || [sdcc](https://archlinux.org/packages/?name=sdcc)

See also [Wikipedia:List of compilers#C compilers](https://en.wikipedia.org/wiki/List_of_compilers#C_compilers).

## Alternative libc implementations

- **[dietlibc](https://en.wikipedia.org/wiki/dietlibc)** — a libc optimized for small size
  <http://www.fefe.de/dietlibc/> || [dietlibc](https://aur.archlinux.org/packages/dietlibc/) (AUR)

- **[musl](https://en.wikipedia.org/wiki/musl)** — Lightweight implementation of C standard library.
  <https://musl.libc.org/> || [musl](https://archlinux.org/packages/?name=musl)

## Libraries

- [FFmpeg](FFmpeg.md) - includes libav, the audio and video library (not to be confused with the FFmpeg fork of the same name).
- **[GLib](https://en.wikipedia.org/wiki/GLib)** — Low-level system library by [GNOME](GNOME.md), includes [GObject](https://en.wikipedia.org/wiki/GObject) and [GIO](https://en.wikipedia.org/wiki/GIO).
  <https://wiki.gnome.org/Projects/GLib> || [glib2](https://archlinux.org/packages/?name=glib2)

- [GStreamer](GStreamer.md) – pipeline-based multimedia framework
- **[Libcvec](Libcvec.md)** — An open-source [C](https://en.wikipedia.org/wiki/C_%28programming_language%29) library for [std::vector](https://en.wikipedia.org/wiki/Sequence_container_%28C%2B%2B%29#Vector)-like containers like in [C++](https://en.wikipedia.org/wiki/C%2B%2B).
  <https://tvoygit.ru/vi_is_lonely/libcvec> || [libcvec](https://aur.archlinux.org/packages/libcvec/) (AUR)

See also:

- [Archiving and compression#Compression libraries](Archiving_and_compression.md#compression-libraries)
- [Wikipedia:Category:C (programming language) libraries](https://en.wikipedia.org/wiki/Category:C_%28programming_language%29_libraries)
- [A list of open source C libraries](https://en.cppreference.com/w/c/links/libs)

## See also

- [man pages](Man_page.md) in section 2 for system calls — see [intro(2)](https://man.archlinux.org/man/intro.2)
- [man pages](Man_page.md) in section 3 for library functions — see [intro(3)](https://man.archlinux.org/man/intro.3)
- [GCC and Make – Compiling, Linking and Building C/C++ Applications](https://www3.ntu.edu.sg/home/ehchua/programming/cpp/gcc_make.html)
- [SEI CERT C Coding Standard](https://wiki.sei.cmu.edu/confluence/display/c/SEI+CERT+C+Coding+Standard)
- [#C IRC channel](https://iso-9899.info/)
