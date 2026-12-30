---
title: "Kernel"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Kernel"
license: "GFDL-1.3-or-later"
aliases: ["Kernels", "Linux", "Linux kernel", "Vmlinuz"]
categories: ["Kernel", "Lists of software"]
revision: 888695
updated: "2026-10-25"
---

# Kernel

**Related articles**

- [/Arch build system](Kernel/Arch_build_system.md)
- [/Traditional compilation](Kernel/Traditional_compilation.md)
- [Compile kernel module](Compile_kernel_module.md)
- [Kernel modules](Kernel_module.md)
- [kernel-install](Kernel-install.md)
- [sysctl](Sysctl.md)

According to Wikipedia:

The [Linux kernel](https://en.wikipedia.org/wiki/Linux_kernel) is an open-source monolithic Unix-like computer [operating system kernel](https://en.wikipedia.org/wiki/Kernel_%28operating_system%29).

[Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) is based on the Linux kernel. There are various alternative Linux kernels available for Arch Linux in addition to the latest stable kernel. This article lists some of the options available in the repositories with a brief description of each. There is also a description of patches that can be applied to the system's kernel. The article ends with an overview of custom kernel compilation with links to various methods.

Kernel packages are [installed](Help/Reading.md#installation-of-packages) under the `/usr/lib/modules/` path and subsequently used to copy the [vmlinuz](https://en.wikipedia.org/wiki/vmlinuz) executable image to `/boot/`. [\[1\]](https://archlinux.org/news/new-kernel-packages-and-mkinitcpio-hooks/) When installing a different kernel or switching between multiple kernels, you must configure your [boot loader](Arch_boot_process.md#boot-loader) to reflect the changes. For downgrading the kernel to an older version, see [Downgrading packages#Downgrading the kernel](https://wiki.archlinux.org/title/Downgrading_packages#Downgrading_the_kernel).

## Officially supported kernels

Community support on [forum](https://bbs.archlinux.org/viewforum.php?id=22) and [bug reporting](https://wiki.archlinux.org/title/Bug_reporting_guidelines) is available for officially supported kernels.

- **Stable** — Vanilla Linux kernel and modules, with a few patches applied.
  <https://www.kernel.org/> || [linux](https://archlinux.org/packages/?name=linux)

- **Hardened** — A security-focused Linux kernel applying a set of hardening patches to mitigate kernel and userspace exploits. It also enables more upstream kernel hardening features than [linux](https://archlinux.org/packages/?name=linux).
  <https://github.com/anthraxx/linux-hardened> || [linux-hardened](https://archlinux.org/packages/?name=linux-hardened)

- **Longterm** — Long-term support (LTS) Linux kernel and modules. Useful when using out-of-tree modules which may not issue timely releases compatible with the latest stable kernel.
  <https://www.kernel.org/> || [linux-lts](https://archlinux.org/packages/?name=linux-lts)

- **[Realtime kernel](Realtime_kernel.md)** — Maintained by a small group of core developers led by [Ingo Molnár](https://en.wikipedia.org/wiki/en:Ingo_Moln%C3%A1r). This patch allows nearly all of the kernel to be preempted, with the exception of a few very small regions of code ("raw_spinlock critical regions"). This is done by replacing most kernel spinlocks with mutexes that support priority inheritance, as well as moving all interrupt and software interrupts to kernel threads.
  <https://wiki.linuxfoundation.org/realtime/start> || [linux-rt](https://archlinux.org/packages/?name=linux-rt), [linux-rt-lts](https://archlinux.org/packages/?name=linux-rt-lts)

- **Zen Kernel** — Result of a collaborative effort of kernel hackers to provide the best Linux kernel possible for everyday systems. For more details see [upstream's Wiki](https://github.com/zen-kernel/zen-kernel/wiki).
  <https://github.com/zen-kernel/zen-kernel> || [linux-zen](https://archlinux.org/packages/?name=linux-zen)

## Compilation

Following methods can be used to compile your own kernel:

- **[/Arch Build System](Kernel/Arch_build_system.md)**: Takes advantage of the high quality of existing [linux](https://archlinux.org/packages/?name=linux) [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) and the benefits of [package management](https://en.wikipedia.org/wiki/Package_management_system).
- **[/Traditional compilation](Kernel/Traditional_compilation.md)**: Involves manually downloading a source tarball, and compiling in your home directory as a normal user.

> **Warning:**
> - Using custom kernels may cause all kinds of stability and reliability issues, including data loss. Having [backups](System_maintenance.md#backup) is strongly advised.
> - Arch Linux only has official support for [#Officially supported kernels](Kernel.md#officially-supported-kernels). When using a different kernel, please mention so in support requests.

> **Tip:**
> - Best way to increase the speed of your system is to first tailor your kernel configuration to your architecture and processor type.
> - You can reduce the size of your kernel (and therefore build time) by not including support for things you do not have or use. For example support for things like Bluetooth, video4linux, 1000Mbit Ethernet, etc.
>
> The `config` files for the Arch kernel packages are in the Arch package source files (for example, [\[2\]](https://gitlab.archlinux.org/archlinux/packaging/packages/linux) linked from [linux](https://archlinux.org/packages/?name=linux)). The `config` file of your currently running kernel may also be available in your file system at `/proc/config.gz` if the `CONFIG_IKCONFIG_PROC` kernel option is enabled.

Some of the listed packages may also be available as binary packages via [Unofficial user repositories](https://wiki.archlinux.org/title/Unofficial_user_repositories).

### kernel.org kernels

- **Git** — Linux kernel and modules built using sources from Linus Torvalds' Git repository.
  <https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git> || [linux-git](https://aur.archlinux.org/packages/linux-git/) (AUR)

- **Mainline** — Kernels where all new features are introduced, released every 2-3 months.
  <https://www.kernel.org/> || [linux-mainline](https://aur.archlinux.org/packages/linux-mainline/) (AUR)

- **Next** — Bleeding edge kernels with features pending to be merged into next mainline release.
  <https://www.kernel.org/doc/man-pages/linux-next.html> || [linux-next-git](https://aur.archlinux.org/packages/linux-next-git/) (AUR)

- **DRM** — Linux kernel with bleeding-edge GPU drivers.
  <https://gitlab.freedesktop.org/drm> || [linux-drm-tip-git](https://aur.archlinux.org/packages/linux-drm-tip-git/) (AUR), [linux-drm-next-git](https://aur.archlinux.org/packages/linux-drm-next-git/) (AUR)

- **Longterm** — Long-term support (LTS) Linux kernel and modules.
  <https://www.kernel.org/> || [linux-lts612](https://aur.archlinux.org/packages/linux-lts612/) (AUR), [linux-lts66](https://aur.archlinux.org/packages/linux-lts66/) (AUR), [linux-lts61](https://aur.archlinux.org/packages/linux-lts61/) (AUR), [linux-lts515](https://aur.archlinux.org/packages/linux-lts515/) (AUR), [linux-lts510](https://aur.archlinux.org/packages/linux-lts510/) (AUR)

### Unofficial kernels

- **linux-cachyos** — The Linux SCHED-EXT + BORE + "Cachy sauce" kernel, with other patches and improvements kernel and modules.
  <https://github.com/CachyOS/linux-cachyos> || [linux-cachyos](https://aur.archlinux.org/packages/linux-cachyos/) (AUR)

- **[Libre](https://en.wikipedia.org/wiki/Linux-libre)** — Without [proprietary](https://en.wikipedia.org/wiki/Proprietary_device_driver) or [obfuscated](https://en.wikipedia.org/wiki/Obfuscated_code) device drivers.
  <https://www.fsfla.org/ikiwiki/selibre/linux-libre/> || [linux-libre](https://aur.archlinux.org/packages/linux-libre/) (AUR)

- **Liquorix** — Kernel replacement built using Debian-targeted configuration and the Zen kernel sources. Designed for desktop, multimedia, and gaming workloads, it is often used as a Debian Linux performance replacement kernel. Damentz, the maintainer of the Liquorix patchset, is a developer for the Zen patchset as well.
  <https://liquorix.net> || [linux-lqx](https://aur.archlinux.org/packages/linux-lqx/) (AUR)

- **pf-kernel** — Provides a handful of awesome features which are not merged into a kernel mainline. Maintained by a kernel engineer. If the port for the included patch for new kernels was not released officially, the patchset provides and supports patch ports to new kernels. The current most prominent patches of linux-pf are UKSM, DDCCI, v4l2loopback and BBRv3.
  <https://pfkernel.natalenko.name> || Packages:
  - [Repository](https://wiki.archlinux.org/title/Unofficial_user_repositories#post-factum_kernels), [linux-pf](https://aur.archlinux.org/packages/linux-pf/) (AUR) by pf-kernel developer [post-factum](https://aur.archlinux.org/account/post-factum)

- **Project C** — Kernel with Alfred Chen's Project C patch set (BMQ and PDS schedulers).
  <https://gitlab.com/alfredchen/projectc> || [linux-prjc](https://aur.archlinux.org/packages/linux-prjc/) (AUR)

- **Nitrous** — Modified Linux kernel optimized for Skylake and newer.
  <https://gitlab.com/xdevs23/linux-nitrous> || [linux-nitrous](https://aur.archlinux.org/packages/linux-nitrous/) (AUR)

- **Tachyon** — Patches from Intel's Clear Linux project, now forked over to a new project as the Clear Linux project has been abandoned. Provides performance and security optimizations.
  <https://git.staropensource.de/StarOpenSource/Linux-Tachyon> || [linux-tachyon](https://aur.archlinux.org/packages/linux-tachyon/) (AUR)

- **tkg** — A highly customizable kernel build system that provides a selection of patches and tweaks aiming for better desktop and gaming performance. It is maintained by Etienne Juvigny. Amongst other patches, it offers various CPU schedulers: CFS, Project C PDS, Project C BMQ, MuQSS and CacULE.
  <https://github.com/Frogging-Family/linux-tkg> || available in [chaotic-aur](https://wiki.archlinux.org/title/Unofficial_user_repositories#chaotic-aur).

- **VFIO** — The Linux kernel and a few patches written by Alex Williamson (acs override and i915) to enable the ability to do PCI Passthrough with KVM on some machines.
  <https://lwn.net/Articles/499240/> || [linux-vfio](https://aur.archlinux.org/packages/linux-vfio/) (AUR), [linux-vfio-lts](https://aur.archlinux.org/packages/linux-vfio-lts/) (AUR)

- **XanMod** — Aiming to take full advantage in high-performance workstations, gaming desktops, media centers and others and built to provide a more rock-solid, responsive and smooth desktop experience. This kernel uses the BFQ I/O scheduler, [TCP BBRv3](https://github.com/google/bbr/tree/v3) congestion control, x86_64 advanced instruction set support, partial clear linux patchset, and other default changes.
  <https://xanmod.org/> || [linux-xanmod](https://aur.archlinux.org/packages/linux-xanmod/) (AUR), [linux-xanmod-lts](https://aur.archlinux.org/packages/linux-xanmod-lts/) (AUR), [linux-xanmod-rt](https://aur.archlinux.org/packages/linux-xanmod-rt/) (AUR), [linux-xanmod-bore](https://aur.archlinux.org/packages/linux-xanmod-bore/) (AUR)

Many of these unofficial kernels contain features that need to be enabled manually. Try reading the documentation in the patches themselves (many already include changes to the `Documentation/` directory in the kernel source) or searching up the name of the patchset on the web.

## Troubleshooting

### Kernel panics

A *kernel panic* occurs when the Linux kernel enters an unrecoverable failure state. The state typically originates from buggy hardware drivers resulting in the machine being deadlocked, non-responsive, and requiring a reboot. Just prior to deadlock, a diagnostic message is generated, consisting of: the *machine state* when the failure occurred, a *call trace* leading to the kernel function that recognized the failure, and a listing of currently loaded modules. Thankfully, kernel panics do not happen very often using *mainline* versions of the kernel--such as those supplied by the official repositories--but when they do happen, you need to know how to deal with them.

> **Note:** Kernel panics are sometimes referred to as *oops* or *kernel oops*. While both panics and oops occur as the result of a failure state, an *oops* is more general in that it does not *necessarily* result in a deadlocked machine: sometimes the kernel can recover from an oops by killing the offending task and carrying on.

> **Tip:** Pass the kernel parameter `oops=panic` at boot or write `1` to `/proc/sys/kernel/panic_on_oops` to force a recoverable oops to issue a panic instead. This is advisable if you are concerned about the small chance of system instability resulting from an oops recovery which may make future errors difficult to diagnose.

#### Examine panic message

If a kernel panic occurs very early in the boot process, you may see a message on the console containing `Kernel panic - not syncing:`, but once [systemd](Systemd.md) is running, kernel messages will typically be captured and written to the system log. However, when a panic occurs, the diagnostic message output by the kernel is *almost never* written to the log file on disk because the machine deadlocks before `system-journald` gets the chance.

##### QR code on a blue screen

Since [linux](https://archlinux.org/packages/?name=linux) 6.10 (for `drm_panic`), the kernel will display a panic as a [QR code](https://en.wikipedia.org/wiki/QR_code) (by default) in a blue screen. The *stack trace* is visible at the URL given by the QR code. For Arch Linux, it is a link to <https://panic.archlinux.org/panic_report>. The URL contains various information and the stack trace compressed by gzip and encoded in the [URL fragment](https://en.wikipedia.org/wiki/URL_fragment) which is not transferred to the server (it is processed on the client side).

An example panic with a link and screenshot can be seen in a [forum post](https://bbs.archlinux.org/viewtopic.php?pid=2256536#p2256536).

You can revert to the old behavior by passing the parameter `panic_screen=kmsg` to the `drm` kernel module (or `drm.panic_screen=kmsg` as [kernel parameter](Kernel_parameters.md)) to display the stack trace in a console.

##### Console way

The "old" style way of viewing the crash on the console as it happens is still available (without resorting to setting up a *kdump crashkernel*). Boot with the following kernel parameters and attempting to reproduce the panic on tty1:

```
systemd.journald.forward_to_console=1 console=tty1
```

> **Tip:** In the event that the panic message scrolls away too quickly to examine, try passing the kernel parameter `pause_on_oops=seconds` at boot.

##### Example scenario: bad module

It is possible to make a best guess as to what subsystem or module is causing the panic using the information in the diagnostic message. In this scenario, we have a panic on some imaginary machine during boot. Pay attention to the lines highlighted in **bold**:

```
kernel: BUG: unable to handle kernel NULL pointer dereference at (null) 1
kernel: IP: fw_core_init+0x18/0x1000 [firewire_core] 2
kernel: PGD 718d00067
kernel: P4D 718d00067
kernel: PUD 7b3611067
kernel: PMD 0
kernel:
kernel: Oops: 0002 [#1] PREEMPT SMP
kernel: Modules linked in: firewire_core(+) crc_itu_t cfg80211 rfkill ipt_REJECT nf_reject_ipv4 nf_log_ipv4 nf_log_common xt_LOG nf_conntrack_ipv4 ... 3
kernel: CPU: 6 PID: 1438 Comm: modprobe Tainted: P           O    4.13.3-1-ARCH #1
kernel: Hardware name: Gigabyte Technology Co., Ltd. H97-D3H/H97-D3H-CF, BIOS F5 06/26/2014
kernel: task: ffff9c667abd9e00 task.stack: ffffb53b8db34000
kernel: RIP: 0010:fw_core_init+0x18/0x1000 [firewire_core]
kernel: RSP: 0018:ffffb53b8db37c68 EFLAGS: 00010246
kernel: RAX: 0000000000000000 RBX: 0000000000000000 RCX: 0000000000000000
kernel: RDX: 0000000000000000 RSI: 0000000000000008 RDI: ffffffffc16d3af4
kernel: RBP: ffffb53b8db37c70 R08: 0000000000000000 R09: ffffffffae113e95
kernel: R10: ffffe93edfdb9680 R11: 0000000000000000 R12: ffffffffc16d9000
kernel: R13: ffff9c6729bf8f60 R14: ffffffffc16d5710 R15: ffff9c6736e55840
kernel: FS:  00007f301fc80b80(0000) GS:ffff9c675dd80000(0000) knlGS:0000000000000000
kernel: CS:  0010 DS: 0000 ES: 0000 CR0: 0000000080050033
kernel: CR2: 0000000000000000 CR3: 00000007c6456000 CR4: 00000000001406e0
kernel: Call Trace:
kernel:  do_one_initcall+0x50/0x190 4
kernel:  ? do_init_module+0x27/0x1f2
kernel:  do_init_module+0x5f/0x1f2
kernel:  load_module+0x23f3/0x2be0
kernel:  SYSC_init_module+0x16b/0x1a0
kernel:  ? SYSC_init_module+0x16b/0x1a0
kernel:  SyS_init_module+0xe/0x10
kernel:  entry_SYSCALL_64_fastpath+0x1a/0xa5
kernel: RIP: 0033:0x7f301f3a2a0a
kernel: RSP: 002b:00007ffcabbd1998 EFLAGS: 00000246 ORIG_RAX: 00000000000000af
kernel: RAX: ffffffffffffffda RBX: 0000000000c85a48 RCX: 00007f301f3a2a0a
kernel: RDX: 000000000041aada RSI: 000000000001a738 RDI: 00007f301e7eb010
kernel: RBP: 0000000000c8a520 R08: 0000000000000001 R09: 0000000000000085
kernel: R10: 0000000000000000 R11: 0000000000000246 R12: 0000000000c79208
kernel: R13: 0000000000c8b4d8 R14: 00007f301e7fffff R15: 0000000000000030
kernel: Code: <c7> 04 25 00 00 00 00 01 00 00 00 bb f4 ff ff ff e8 73 43 9c ec 48
kernel: RIP: fw_core_init+0x18/0x1000 [firewire_core] RSP: ffffb53b8db37c68
kernel: CR2: 0000000000000000
kernel: ---[ end trace 71f4306ea1238f17 ]---
kernel: Kernel panic - not syncing: Fatal exception 5
kernel: Kernel Offset: 0x80000000 from 0xffffffff810000000 (relocation range: 0xffffffff800000000-0xfffffffffbffffffff
kernel: ---[ end Kernel panic - not syncing: Fatal exception
```

1. Indicates the type of error that caused the panic. In this case it was a programmer bug.
2. Indicates that the panic happened in a function called *fw_core_init* in module *firewire_core*.
3. Indicates that *firewire_core* was the latest module to be loaded.
4. Indicates that the function that called function *fw_core_init* was *do_one_initcall*.
5. Indicates that this *oops* message is, in fact, a kernel panic and the system is now deadlocked.

We can surmise then, that the panic occurred during the initialization routine of module *firewire_core* as it was loaded. (We might assume then, that the machine's firewire hardware is incompatible with this version of the firewire driver module due to a programmer error, and will have to wait for a new release.) In the meantime, the easiest way to get the machine running again is to prevent the module from being loaded. We can do this in one of two ways:

- If the module is being loaded during the execution of the *initramfs*, reboot with the kernel parameter `rd.blacklist=firewire_core`.
- Otherwise reboot with the kernel parameter `module_blacklist=firewire_core`.

#### Reboot into root shell and fix problem

> **The factual accuracy of this article or section is disputed.** **Reason:** The keyboard does not work in `rd.emergency` so it cannot be used. (Discuss in [Talk:Kernel](https://wiki.archlinux.org/title/Talk:Kernel))

You will need a root shell to make changes to the system so the panic no longer occurs. If the panic occurs on boot, there are several strategies to obtain a root shell before the machine deadlocks:

- Reboot with the kernel parameters `emergency`, `rd.emergency SYSTEMD_SULOGIN_FORCE=1`, or `-b` to receive a prompt to login just after the root filesystem is mounted and `systemd` is started.
  > **Note:** At this point, the root filesystem will be mounted **read-only**. Execute `mount -o remount,rw /` as the root user to make changes.

- Reboot with the kernel parameters `rescue`, `rd.rescue SYSTEMD_SULOGIN_FORCE=1`, `single`, `s`, `S`, or `1` to receive a prompt to login just after local filesystems are mounted.
- Reboot with the kernel parameter `systemd.debug_shell` to obtain a very early root shell on tty9. Switch to it with by pressing `Ctrl+Alt+F9`.
- Experiment by rebooting with different sets of kernel parameters to possibly disable the kernel feature that is causing the panic. Try the "old standbys" `acpi=off` and `nolapic`.
  > **Tip:** See [kernel-parameters.html](https://docs.kernel.org/admin-guide/kernel-parameters.html) for all kernel parameters.

- As a last resort, boot with an [Arch Linux installation medium](https://wiki.archlinux.org/title/Installation_guide#Prepare_an_installation_medium) and mount the root filesystem on `/mnt` then execute `arch-chroot -S /mnt` as the root user.
- Disable the service or program that is causing the panic, roll-back a faulty update, or fix a configuration problem.

> **Tip:** It may be necessary to generate a new [initial ramdisk](https://en.wikipedia.org/wiki/Initial_ramdisk) image if the original became corrupted. This can occur when a kernel update is interrupted. For creating a new one, see [mkinitcpio](Mkinitcpio.md#image-creation-and-activation).

### Debugging regressions

See [General troubleshooting#Debugging regressions](General_troubleshooting.md#debugging-regressions).

Try [linux-mainline](https://aur.archlinux.org/packages/linux-mainline/) (AUR) to check if the issue is already fixed upstream. The pinned comment also mentions a repository which contains already built kernels, so it may not be necessary to build it manually, which can take some time.

It may also be worth considering trying the LTS kernel ([linux-lts](https://archlinux.org/packages/?name=linux-lts)) to debug issues which did not appear recently. Older versions of the LTS kernel can be found in the [Arch Linux Archive](https://wiki.archlinux.org/title/Arch_Linux_Archive).

If the issue still persists, [bisect](Bisecting_bugs_with_Git.md) the [linux-git](https://aur.archlinux.org/packages/linux-git/) (AUR) kernel to identify the source of the problem.

Report the bug in accordance to the kernel process for [reporting regressions](https://docs.kernel.org/admin-guide/reporting-regressions.html). Note that it is not necessary to do a full bisection down to a single commit, it is acceptable to report a range, but the more precise you can be the better your bug report will be handled. Depending on the Bugtracker (`B:`) entry in the [MAINTAINERS](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/MAINTAINERS) file this then entails opening an issue via the subsystems mailing lists, Kernel Bugzilla, or in other issue trackers like the DRM Gitlab. It is important to try the "vanilla" version without any patches to make sure it is not related to them. If a patch causes the issue, report it to the author of the patch.

> **Note:** Bisecting the kernel can take a lot of time since it may need to be rebuilt many times and a typical build may take up to several hours depending on hardware. See also [Bisecting bugs with Git#Speeding up builds](Bisecting_bugs_with_Git.md#speeding-up-builds).

#### stable/linux

Note that, by default, linux-git builds from [Linus' repo](https://kernel.googlesource.com/pub/scm/linux/kernel/git/torvalds/linux) but the Arch official kernel builds from the [stable kernel repo](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git). They do not share the same tags -- e.g. Linus has v5.17 but not v5.17.7. If you know which kernel upgrade introduced the bug for you it might be easier to bisect over the stable repo because its tags match the version numbers of the `linux` package.

You can do this by creating:

`/etc/linux-git/remote`
```
REMOTE="stable/linux"
COMMIT="vM.m.p"  # place the current version here
```

before following the [bisection instructions](Bisecting_bugs_with_Git.md#bisecting) on the [linux-git](https://aur.archlinux.org/packages/linux-git/) (AUR). This will point the downloaded `linux-git/src/linux-torvalds` but point it at `linux-stable` at the version you choose, from which you can start your bisection.

If you successfully identify a bug in stable, [make sure to report it as such](https://docs.kernel.org/admin-guide/reporting-issues.html#reporting-regressions-within-a-stable-and-longterm-kernel-line).

#### Building a smaller kernel

You can shorten kernel build times by building only the modules required by the local system using [modprobed-db](Modprobed-db.md), or by `make localmodconfig`. Of course you can completely drop irrelevant drivers, for example sound drivers to debug a network problem.

## See also

- [O'Reilly - Linux Kernel in a Nutshell](http://www.kroah.com/lkn/) (free ebook)
- [What stable kernel should I use?](http://kroah.com/log/blog/2018/08/24/what-stable-kernel-should-i-use/) by Greg Kroah-Hartman
- [Linux kernel documentation](https://docs.kernel.org/index.html)
