---
title: "The kernel's command-line parameters: randomize_kstack_offset="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=randomize_kstack_offset%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: randomize_kstack_offset=

```
randomize_kstack_offset=
                [KNL,EARLY] Enable or disable kernel stack offset
                randomization, which provides roughly 5 bits of
                entropy, frustrating memory corruption attacks
                that depend on stack address determinism or
                cross-syscall address exposures. This is only
                available on architectures that have defined
                CONFIG_HAVE_ARCH_RANDOMIZE_KSTACK_OFFSET.
                Format: <bool>  (1/Y/y=enable, 0/N/n=disable)
                Default is CONFIG_RANDOMIZE_KSTACK_OFFSET_DEFAULT.
```
