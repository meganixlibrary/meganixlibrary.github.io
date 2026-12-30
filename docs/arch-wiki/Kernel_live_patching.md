---
title: "Kernel live patching"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Kernel_live_patching"
license: "GFDL-1.3-or-later"
categories: ["Kernel"]
revision: 874798
updated: "2026-05-15"
---

# Kernel live patching

**Related articles**

- [Kernel modules](Kernel_module.md)
- [Kernels/Compilation](Kernel.md#compilation)
- [Kexec](Kexec.md)

Kernel Live Patching (KLP) allows quick fixes to the kernel space without rebooting the whole system. Since version 4.0, related patches have been accepted [\[1\]](https://lwn.net/Articles/619390/)[\[2\]](https://lwn.net/Articles/622936/)[\[3\]](https://lwn.net/Articles/634649/), so one can configure their kernel to enable this feature. Generally, KLP is achieved by the following steps:

1. Obtain the source tree of the running kernel
2. Prepare the patch against the kernel
3. Apply some tools (as follows) to help transform and load the patch

Some projects provide the live patching utilities before KLP was officially supported, such as Oracle's ksplice, SuSE's [#kGraft](Kernel_live_patching.md#kgraft), and Red Hat's [#kpatch](Kernel_live_patching.md#kpatch). They implemented the KLP functionality in different ways. The minimalistic functional set of patches that entered the mainstream kernel were derived from kpatch and kGraft.

## kpatch

### Installation

[Install](Help/Reading.md#installation-of-packages) [kpatch](https://aur.archlinux.org/packages/kpatch/) (AUR) for an appropriate kernel and [kpatch-git](https://aur.archlinux.org/packages/kpatch-git/) (AUR) for userspace tools.

You can also manually build a kernel that supports kpatch usage, by enabling `CONFIG_LIVEPATCH`, `CONFIG_DEBUG_INFO`, and `CONFIG_KALLSYMS`.

> **Note:** Remember to update the [boot loader](Arch_boot_process.md#boot-loader) after you install the special kernel.

### Usage

Once both packages are successfully built and after reboot, you may

```
$ export ROOTDIR=some/dir/aur/linux-kpatch/src/linux-x-y
$ cd $ROOTDIR
```

Assume that you have done some modifications and have a patch *some.patch* (against the source tree after a `makepkg -o`, not the vanilla kernel of version *x.y*) in the working directory. Launch the kpatch utility,

```
$ kpatch-build -s $(pwd) -v $(pwd)/vmlinux some.patch
```

This command involves two kernel builds, the original one and the patched one, so it may take a period of time to complete. After the build is over, there should be a *kpatch-some.ko* module in the same directory. And then,

```
# insmod kpatch-some.ko
```

should do the trick.

For further information, please check the manpages or [the GitHub repository](https://github.com/dynup/kpatch).

## kGraft

> **This article or section needs expansion.** **Reason:** No useful information. (Discuss in [Talk:Kernel live patching](https://wiki.archlinux.org/title/Talk:Kernel_live_patching))

KGraft has not been tested in Arch environment.

## See also

- [The kernel document of livepatch](https://docs.kernel.org/livepatch/livepatch.html)
- [wikipedia:Kpatch](https://en.wikipedia.org/wiki/Kpatch)
- [wikipedia:KGraft](https://en.wikipedia.org/wiki/KGraft)
- [wikipedia:Ksplice](https://en.wikipedia.org/wiki/Ksplice)
