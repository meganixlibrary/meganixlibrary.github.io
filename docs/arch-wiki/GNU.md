---
title: "GNU"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNU"
license: "GFDL-1.3-or-later"
aliases: ["Free Software Foundation", "GNU Project"]
categories: ["GNU", "Lists of software"]
revision: 883106
updated: "2026-08-11"
---

# GNU

From [Wikipedia](https://en.wikipedia.org/wiki/GNU):

- [GNU](https://www.gnu.org) is an [operating system](https://en.wikipedia.org/wiki/Operating_system) and an extensive collection of computer software,
- GNU is composed wholly of free software, most of which is licensed under the GNU Project's own General Public License (GPL),
- GNU is a recursive acronym for [GNU's Not Unix!](https://en.wikipedia.org/wiki/GNU#Name).

Because the GNU [kernel](https://en.wikipedia.org/wiki/Kernel_%28operating_system%29)—[Hurd](https://www.gnu.org/software/hurd/hurd.html)—is [not production-ready](https://www.gnu.org/software/hurd/hurd/status.html) , GNU is usually used with the [Linux kernel](https://en.wikipedia.org/wiki/Linux_kernel). There was an [Arch-based distribution](https://wiki.archlinux.org/title/Arch-based_distributions#2021) called [Arch Hurd](https://www.gnu.org/software/hurd/hurd/running/arch_hurd.html), which is inactive. [Hurd package](https://archhurd.org/packages/staging/i686/hurd/) last update was in 2019.

[Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) is such a [GNU/Linux](https://en.wikipedia.org/wiki/GNU/Linux_naming_controversy) distribution, using [GNU software](https://www.gnu.org/software/software#allgnupkgs) such as the [Bash](Bash.md) shell, the GNU [core utilities](Core_utilities.md) —[coreutils](https://archlinux.org/packages/?name=coreutils), the [GNU toolchain](https://en.wikipedia.org/wiki/GNU_toolchain) and numerous other [utilities and libraries](https://en.wikipedia.org/wiki/List_of_GNU_packages).

This page does not attempt to list all of the GNU packages, but only highlights some.

## Texinfo

GNU software is documented using the [Texinfo](Texinfo.md) typesetting syntax. You can view *Info documents* using the *info* program, provided by the [texinfo](https://archlinux.org/packages/?name=texinfo) package. While most GNU software also provides [man pages](Man_page.md), the *Info documents* tend to be more comprehensive and with more features. See [Texinfo/Info#Info pages vs man pages](Texinfo/Info.md#info-pages-vs-man-pages). To view an *Info document*, simply enter:

```
$ info page_name
```

## Base system

- **[Bash](Bash.md)** — It is an sh-compatible shell that incorporates useful features from the Korn shell (ksh) and C shell (csh).
  <https://www.gnu.org/software/bash/> || [bash](https://archlinux.org/packages/?name=bash)

- **[Coreutils](Core_utilities.md)** — Coreutils provides the basic file, shell and text manipulation utilities of the GNU operating system.
  <https://www.gnu.org/software/coreutils/> || [coreutils](https://archlinux.org/packages/?name=coreutils)

- **[GRUB](GRUB.md)** — GRUB is the [boot loader](Arch_boot_process.md#boot-loader) from the GNU project.
  <https://www.gnu.org/software/grub/> || [grub](https://archlinux.org/packages/?name=grub)

- **[gzip](https://en.wikipedia.org/wiki/gzip)** — gzip is both a file format and a software application for compression and decompression.
  <https://www.gnu.org/software/gzip/> || [gzip](https://archlinux.org/packages/?name=gzip)

- **[tar](Archiving_and_compression.md)** — It provides the ability to create or decompress tar archives, as well as various other kinds of manipulation.
  <https://www.gnu.org/software/tar/> || [tar](https://archlinux.org/packages/?name=tar)

## Toolchain

Most tools of the [GNU toolchain](https://en.wikipedia.org/wiki/GNU_toolchain) are dependencies of the [base-devel](https://archlinux.org/packages/?name=base-devel) package, except *glibc* (required by [base](https://archlinux.org/packages/?name=base)) and GDB.

- **[Binutils](https://en.wikipedia.org/wiki/GNU_Binutils)** — A set of programs to assemble and manipulate binary and object files. Includes [ld](https://en.wikipedia.org/wiki/GNU_linker).
  <https://www.gnu.org/software/binutils/> || [binutils](https://archlinux.org/packages/?name=binutils)

- **[Bison](https://en.wikipedia.org/wiki/GNU_Bison)** — The GNU general-purpose parser generator.
  <https://www.gnu.org/software/bison/bison.html> || [bison](https://archlinux.org/packages/?name=bison)

- **[GCC](GNU_Compiler_Collection.md)** — The GNU Compiler Collection - C and C++ frontends.
  <https://gcc.gnu.org/> || [gcc](https://archlinux.org/packages/?name=gcc)

- **[GDB](https://en.wikipedia.org/wiki/GNU_Debugger)** — The GNU Debugger.
  <https://www.gnu.org/software/gdb/> || [gdb](https://archlinux.org/packages/?name=gdb)

- **[glibc](https://en.wikipedia.org/wiki/GNU_C_Library)** — GNU's implementation of the C library.
  <https://www.gnu.org/software/libc/> || [glibc](https://archlinux.org/packages/?name=glibc) (required by [base](https://archlinux.org/packages/?name=base))

- **[m4](https://en.wikipedia.org/wiki/GNU_m4)** — The GNU macro processor.
  <https://www.gnu.org/software/m4/> || [m4](https://archlinux.org/packages/?name=m4)

- **[make](https://en.wikipedia.org/wiki/Make_%28software%29)** — GNU make utility to maintain groups of programs.
  <https://www.gnu.org/software/make> || [make](https://archlinux.org/packages/?name=make)

### Build system

From [Wikipedia](https://en.wikipedia.org/wiki/GNU_build_system):

The GNU Build System, also known as the Autotools, is a suite of programming tools designed to assist in making source code packages portable to many Unix-like systems.

- **[Autoconf](https://en.wikipedia.org/wiki/Autoconf)** — Tool for automatically configuring source code.
  <https://www.gnu.org/software/autoconf> || [autoconf](https://archlinux.org/packages/?name=autoconf)

- **[Automake](https://en.wikipedia.org/wiki/Automake)** — Tool for automatically creating Makefiles.
  <https://www.gnu.org/software/automake> || [automake](https://archlinux.org/packages/?name=automake)

- **[Libtool](https://en.wikipedia.org/wiki/GNU_Libtool)** — A generic library support script.
  <https://www.gnu.org/software/libtool> || [libtool](https://archlinux.org/packages/?name=libtool)

## Other software

Many other optional GNU tools are available in the [official repositories](https://wiki.archlinux.org/title/Official_repositories):

- **[Aspell](Language_checking.md#spell-checkers)** — A spell checker.
  <http://aspell.net> || [aspell](https://archlinux.org/packages/?name=aspell)

- **[bc](https://en.wikipedia.org/wiki/bc_%28programming_language%29#GNU_bc)** — An arbitrary precision calculator language.
  <https://www.gnu.org/software/bc> || [bc](https://archlinux.org/packages/?name=bc)

- **[ddrescue](Disk_cloning.md#using-ddrescue)** — A data recovery tool.
  <https://www.gnu.org/software/ddrescue> || [ddrescue](https://archlinux.org/packages/?name=ddrescue)

- **[Emacs](Emacs.md)** — An extensible, customizable, self-documenting text editor.
  <https://www.gnu.org/software/emacs> || [emacs](https://archlinux.org/packages/?name=emacs), [emacs-nox](https://archlinux.org/packages/?name=emacs-nox)

- **[FreeFont](https://en.wikipedia.org/wiki/GNU_FreeFont)** — A free family of scalable outline fonts.
  <https://www.gnu.org/software/freefont> || [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts)

- **[GIMP](GIMP.md)** — An image editor.
  <https://www.gimp.org> || [gimp](https://archlinux.org/packages/?name=gimp)

- **[GnuCash](https://en.wikipedia.org/wiki/GnuCash)** — An accounting program.
  <https://www.gnucash.org> || [gnucash](https://archlinux.org/packages/?name=gnucash)

- **[Gnumeric](List_of_applications/Documents/office.md#spreadsheets)** — A spreadsheet software.
  <http://www.gnumeric.org> || [gnumeric](https://archlinux.org/packages/?name=gnumeric)

- **[GnuPG](GnuPG.md)** — An OpenPGP implementation.
  <https://www.gnupg.org> || [gnupg](https://archlinux.org/packages/?name=gnupg)

- **[Indent](https://en.wikipedia.org/wiki/Indent_%28Unix%29#GNU_Indent)** — C language source code formatting program.
  <https://www.gnu.org/software/indent> || [indent](https://archlinux.org/packages/?name=indent)

- **Jami** — Peer-to-peer communication solution.
  <https://jami.net> || [jami-qt](https://archlinux.org/packages/?name=jami-qt), [jami-daemon](https://archlinux.org/packages/?name=jami-daemon)

- **[LilyPond](LilyPond.md)** — A music engraving program.
  <https://lilypond.org> || [lilypond](https://archlinux.org/packages/?name=lilypond)

- **[Mailman](Mailman.md)** — A mailing list manager.
  <https://www.list.org> || [mailman3](https://archlinux.org/packages/?name=mailman3)

- **[Midnight Commander](Midnight_Commander.md)** — A two-pane terminal file manager.
  <https://midnight-commander.org> || [mc](https://archlinux.org/packages/?name=mc)

- **[nano](Nano.md)** — A command-line text editor.
  <https://www.nano-editor.org> || [nano](https://archlinux.org/packages/?name=nano)

- **[Ocrad](https://en.wikipedia.org/wiki/Ocrad)** — OCR program based on a feature extraction method.
  <https://www.gnu.org/software/ocrad> || [ocrad](https://archlinux.org/packages/?name=ocrad)

- **[Octave](Octave.md)** — A scientific programming language.
  <https://octave.org> || [octave](https://archlinux.org/packages/?name=octave)

- **[Parted](Parted.md)** — A partition manager.
  <https://www.gnu.org/software/parted> || [parted](https://archlinux.org/packages/?name=parted)

- **[plotutils](https://en.wikipedia.org/wiki/plotutils)** — Set of utilities and libraries for plotting.
  <https://www.gnu.org/software/plotutils> || [plotutils](https://archlinux.org/packages/?name=plotutils)

- **[Readline](Readline.md)** — A line-editing library for command-line interfaces.
  <https://tiswww.cwru.edu/php/chet/readline/rltop.html> || [readline](https://archlinux.org/packages/?name=readline)

- **[Screen](GNU_Screen.md)** — A terminal multiplexer.
  <https://www.gnu.org/software/screen> || [screen](https://archlinux.org/packages/?name=screen)

- **Stow** — Manage installation of multiple softwares in the same directory tree.
  <https://www.gnu.org/software/stow> || [stow](https://archlinux.org/packages/?name=stow)

- **[Units](https://en.wikipedia.org/wiki/GNU_Units)** — Converts between different units.
  <https://www.gnu.org/software/units> || [units](https://aur.archlinux.org/packages/units/) (AUR)

- **[Wget](Wget.md)** — Network utility to retrieve files from the web.
  <https://www.gnu.org/software/wget> || [wget](https://archlinux.org/packages/?name=wget)

- **Zile** — A lightweight clone of emacs.
  <https://www.gnu.org/software/zile> || [zile](https://aur.archlinux.org/packages/zile/) (AUR)

## See also

- [The GNU Manifesto](https://www.gnu.org/gnu/manifesto)
