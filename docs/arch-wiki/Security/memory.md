---
title: "Security: Memory"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Memory"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Memory

The Linux kernel has settings for [memory management](https://docs.kernel.org/admin-guide/mm/index.html). The repository kernels enable the Linux [Address Space Layout Randomization (ASLR)](https://en.wikipedia.org/wiki/Address_space_layout_randomization):

`$ cat /proc/sys/kernel/randomize_va_space`
```
2
```

A runtime configuration of `2` is the maximum, but further configuration can be done, see [#Userspace ASLR comparison](kernel-hardening.md#userspace-aslr-comparison).

The kernel's memory allocation also allows configuration for the sanitization of memory.[\[3\]](https://www.openwall.com/lists/kernel-hardening/2019/06/26/5) For example, [linux](https://archlinux.org/packages/?name=linux) defaults to:

`# journalctl -kg 'mem auto-init'`
```
archlinux kernel: mem auto-init: stack:all(zero), heap alloc:on, heap free:off
```

The CPU stack clearing (`stack:all(zero]`) is set during compilation, the memory pool sanitization (`heap allow:on` and `heap free:off`) can be configured via the [kernel parameters](../Kernel_parameters.md) `init_on_alloc` and `init_on_free`. For example, after adding `init_on_free=1`:

`# journalctl -kg 'mem auto-init'`
```
archlinux kernel: mem auto-init: stack:all(zero), heap alloc:on, heap free:on
```

## Hardened malloc

[hardened_malloc](https://aur.archlinux.org/packages/hardened_malloc/) (AUR) is a hardened replacement for [glibc](https://en.wikipedia.org/wiki/GNU_C_Library)'s malloc(). The project was originally developed for integration into Android's [Bionic](https://en.wikipedia.org/wiki/Bionic_%28software%29) and [musl](https://en.wikipedia.org/wiki/musl) by Daniel Micay, of [GrapheneOS](https://en.wikipedia.org/wiki/GrapheneOS), but he has also built in support for standard Linux distributions on the x86_64 architecture.
