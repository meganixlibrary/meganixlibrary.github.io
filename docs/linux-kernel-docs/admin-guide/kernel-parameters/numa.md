---
title: "The kernel's command-line parameters: numa="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=numa%3Doff,-%5BKNL%2C"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: numa=

```
numa=off        [KNL, ARM64, PPC, RISCV, SPARC, X86, EARLY]
                Disable NUMA, Only set up a single NUMA node
                spanning all memory.

numa=fake=<size>[MG]
                [KNL, ARM64, RISCV, X86, EARLY]
                If given as a memory unit, fills all system RAM with
                nodes of size interleaved over physical nodes.

numa=fake=<N>
                [KNL, ARM64, RISCV, X86, EARLY]
                If given as an integer, fills all system RAM with N
                fake nodes interleaved over physical nodes.

numa=fake=<N>U
                [KNL, ARM64, RISCV, X86, EARLY]
                If given as an integer followed by 'U', it will
                divide each physical node into N emulated nodes.

numa=noacpi     [X86] Don't parse the SRAT table for NUMA setup

numa=nohmat     [X86] Don't parse the HMAT table for NUMA setup, or
                soft-reserved memory partitioning.
```
