---
title: "Security: Kernel hardening"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Kernel_hardening"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Kernel hardening

## Kernel self-protection / exploit mitigation

The [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) package uses a [basic kernel hardening patch set](https://github.com/anthraxx/linux-hardened) and more security-focused compile-time configuration options than the [linux](https://archlinux.org/packages/?name=linux) package. A custom build can be made to choose a different compromise between security and performance than the security-leaning defaults.

However, it should be noted that several packages (such as [throttled](https://archlinux.org/packages/?name=throttled)) will not work when using this kernel.

If you use an out-of-tree driver such as [NVIDIA](../NVIDIA.md), you may need to switch to its [DKMS](../Dynamic_Kernel_Module_Support.md) package.

### Userspace ASLR comparison

The [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) package provides an improved implementation of Address Space Layout Randomization for userspace processes. The [paxtest](https://archlinux.org/packages/?name=paxtest) command can be used to obtain an estimate of the provided entropy:

#### 64-bit processes

`linux-hardened 5.4.21.a-1-hardened`
```
Anonymous mapping randomization test     : 32 quality bits (guessed)
Heap randomization test (ET_EXEC)        : 40 quality bits (guessed)
Heap randomization test (PIE)            : 40 quality bits (guessed)
Main executable randomization (ET_EXEC)  : 32 quality bits (guessed)
Main executable randomization (PIE)      : 32 quality bits (guessed)
Shared library randomization test        : 32 quality bits (guessed)
VDSO randomization test                  : 32 quality bits (guessed)
Stack randomization test (SEGMEXEC)      : 40 quality bits (guessed)
Stack randomization test (PAGEEXEC)      : 40 quality bits (guessed)
Arg/env randomization test (SEGMEXEC)    : 44 quality bits (guessed)
Arg/env randomization test (PAGEEXEC)    : 44 quality bits (guessed)
Offset to library randomisation (ET_EXEC): 34 quality bits (guessed)
Offset to library randomisation (ET_DYN) : 34 quality bits (guessed)
Randomization under memory exhaustion @~0: 32 bits (guessed)
Randomization under memory exhaustion @0 : 32 bits (guessed)
```

`linux 5.5.5-arch1-1`
```
Anonymous mapping randomization test     : 28 quality bits (guessed)
Heap randomization test (ET_EXEC)        : 28 quality bits (guessed)
Heap randomization test (PIE)            : 28 quality bits (guessed)
Main executable randomization (ET_EXEC)  : 28 quality bits (guessed)
Main executable randomization (PIE)      : 28 quality bits (guessed)
Shared library randomization test        : 28 quality bits (guessed)
VDSO randomization test                  : 20 quality bits (guessed)
Stack randomization test (SEGMEXEC)      : 30 quality bits (guessed)
Stack randomization test (PAGEEXEC)      : 30 quality bits (guessed)
Arg/env randomization test (SEGMEXEC)    : 22 quality bits (guessed)
Arg/env randomization test (PAGEEXEC)    : 22 quality bits (guessed)
Offset to library randomisation (ET_EXEC): 28 quality bits (guessed)
Offset to library randomisation (ET_DYN) : 28 quality bits (guessed)
Randomization under memory exhaustion @~0: 29 bits (guessed)
Randomization under memory exhaustion @0 : 29 bits (guessed)
```

`linux-lts 4.19.101-1-lts`
```
Anonymous mapping randomization test     : 28 quality bits (guessed)
Heap randomization test (ET_EXEC)        : 28 quality bits (guessed)
Heap randomization test (PIE)            : 28 quality bits (guessed)
Main executable randomization (ET_EXEC)  : 28 quality bits (guessed)
Main executable randomization (PIE)      : 28 quality bits (guessed)
Shared library randomization test        : 28 quality bits (guessed)
VDSO randomization test                  : 19 quality bits (guessed)
Stack randomization test (SEGMEXEC)      : 30 quality bits (guessed)
Stack randomization test (PAGEEXEC)      : 30 quality bits (guessed)
Arg/env randomization test (SEGMEXEC)    : 22 quality bits (guessed)
Arg/env randomization test (PAGEEXEC)    : 22 quality bits (guessed)
Offset to library randomisation (ET_EXEC): 28 quality bits (guessed)
Offset to library randomisation (ET_DYN) : 28 quality bits (guessed)
Randomization under memory exhaustion @~0: 28 bits (guessed)
Randomization under memory exhaustion @0 : 28 bits (guessed)
```

#### 32-bit processes (on an x86_64 kernel)

`linux-hardened`
```
Anonymous mapping randomization test     : 16 quality bits (guessed)
Heap randomization test (ET_EXEC)        : 22 quality bits (guessed)
Heap randomization test (PIE)            : 27 quality bits (guessed)
Main executable randomization (ET_EXEC)  : No randomization
Main executable randomization (PIE)      : 18 quality bits (guessed)
Shared library randomization test        : 16 quality bits (guessed)
VDSO randomization test                  : 16 quality bits (guessed)
Stack randomization test (SEGMEXEC)      : 24 quality bits (guessed)
Stack randomization test (PAGEEXEC)      : 24 quality bits (guessed)
Arg/env randomization test (SEGMEXEC)    : 28 quality bits (guessed)
Arg/env randomization test (PAGEEXEC)    : 28 quality bits (guessed)
Offset to library randomisation (ET_EXEC): 18 quality bits (guessed)
Offset to library randomisation (ET_DYN) : 16 quality bits (guessed)
Randomization under memory exhaustion @~0: 18 bits (guessed)
Randomization under memory exhaustion @0 : 18 bits (guessed)
```

`linux`
```
Anonymous mapping randomization test     : 8 quality bits (guessed)
Heap randomization test (ET_EXEC)        : 13 quality bits (guessed)
Heap randomization test (PIE)            : 13 quality bits (guessed)
Main executable randomization (ET_EXEC)  : No randomization
Main executable randomization (PIE)      : 8 quality bits (guessed)
Shared library randomization test        : 8 quality bits (guessed)
VDSO randomization test                  : 8 quality bits (guessed)
Stack randomization test (SEGMEXEC)      : 19 quality bits (guessed)
Stack randomization test (PAGEEXEC)      : 19 quality bits (guessed)
Arg/env randomization test (SEGMEXEC)    : 11 quality bits (guessed)
Arg/env randomization test (PAGEEXEC)    : 11 quality bits (guessed)
Offset to library randomisation (ET_EXEC): 8 quality bits (guessed)
Offset to library randomisation (ET_DYN) : 13 quality bits (guessed)
Randomization under memory exhaustion @~0: No randomization
Randomization under memory exhaustion @0 : No randomization
```

#### Manual configuration

You can achieve the same effect on kernels other than [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) using the following sysctl parameters:

`/etc/sysctl.d/51-aslr.conf`
```
vm.mmap_rnd_bits = 32
vm.mmap_rnd_compat_bits = 16
```

## Restricting access to kernel pointers in the proc file system

Setting `kernel.kptr_restrict` to 1 will hide kernel symbol addresses in `/proc/kallsyms` from regular users without `CAP_SYSLOG`, making it more difficult for kernel exploits to resolve addresses/symbols dynamically. This will not help that much on a pre-compiled Arch Linux kernel, since a determined attacker could just download the kernel package and get the symbols manually from there, but if you are compiling your own kernel, this can help mitigating local root exploits. This will break some [perf](https://archlinux.org/packages/?name=perf) commands when used by non-root users (but many [perf](https://archlinux.org/packages/?name=perf) features require root access anyway). See [FS#34323](https://bugs.archlinux.org/task/34323) for more information.

Setting `kernel.kptr_restrict` to 2 will hide kernel symbol addresses in `/proc/kallsyms` regardless of privileges.

`/etc/sysctl.d/51-kptr-restrict.conf`
```
kernel.kptr_restrict = 1
```

> **Note:** [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) sets `kptr_restrict=2` by default rather than `0`.

## BPF hardening

BPF is a system used to load and execute bytecode within the kernel dynamically during runtime. It is used in a number of Linux kernel subsystems such as networking (e.g. XDP, tc), tracing (e.g. kprobes, uprobes, tracepoints) and security (e.g. seccomp). It is also useful for advanced network security, performance profiling and dynamic tracing.

BPF was originally an acronym of [Berkeley Packet Filter](https://en.wikipedia.org/wiki/Berkeley_Packet_Filter) since the original classic BPF was used for packet capture tools for BSD. This eventually evolved into Extended BPF (eBPF), which was shortly afterwards renamed to just BPF (not an acronym). BPF should not be confused with packet filtering tools like iptables or netfilter, although BPF can be used to implement packet filtering tools.

BPF code may be either interpreted or compiled using a [Just-In-Time (JIT) compiler](https://en.wikipedia.org/wiki/Just-in-time_compilation). The Arch kernel is built with `CONFIG_BPF_JIT_ALWAYS_ON` which disables the BPF interpreter and forces all BPF to use JIT compilation. This makes it harder for an attacker to use BPF to escalate attacks that exploit SPECTRE-style vulnerabilities. See [the kernel patch which introduced CONFIG_BPF_JIT_ALWAYS_ON](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=290af86629b25ffd1ed6232c4e9107da031705cb) for more details.

The kernel includes a hardening feature for JIT-compiled BPF which can mitigate some types of JIT spraying attacks at the cost of performance and the ability to trace and debug many BPF programs. It may be enabled by setting `net.core.bpf_jit_harden` to `1` (to enable hardening of unprivileged code) or `2` (to enable hardening of all code).

See the `net.core.bpf_*` settings in the [kernel documentation](https://docs.kernel.org/admin-guide/sysctl/net.html) for more details.

> **Tip:**
> - [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) sets `net.core.bpf_jit_harden=2` by default rather than `0`.
> - By default, BPF programs can be run even by unprivileged users. To change that behaviour set `kernel.unprivileged_bpf_disabled=1`[\[14\]](https://access.redhat.com/security/cve/cve-2021-33624).

## ptrace scope

The [ptrace(2)](https://man.archlinux.org/man/ptrace.2) syscall provides a means by which one process (the "tracer") may observe and control the execution of another process (the "tracee"), and examine and change the tracee's memory and registers. `ptrace` is commonly used by debugging tools including *gdb*, *strace*, *perf*, *reptyr* and other debuggers. However, it also provides a means by which a malicious process can read data from and take control of other processes.

Arch enables the [Yama LSM](https://docs.kernel.org/admin-guide/LSM/Yama.html) by default, which provides a `kernel.yama.ptrace_scope` [kernel parameter](../Kernel_parameters.md). This parameter is set to `1` (restricted) by default which prevents tracers from performing a `ptrace` call on traces outside of a restricted scope unless the tracer is privileged or has the `CAP_SYS_PTRACE` [capability](../Capabilities.md). This is a significant improvement in security compared to the classic permissions. Without this module, there is no separation between processes running as the same user (in the absence of additional security layers such as [pid_namespaces(7)](https://man.archlinux.org/man/pid_namespaces.7)).

> **Note:** By default, you can still use tools which require `ptrace` by running them as privileged processes, e.g. using [sudo](../Sudo.md).

If you do not need to use debugging tools, consider setting `kernel.yama.ptrace_scope` to `2` (admin-only) or `3` (no `ptrace` possible) to harden the system.

> **Note:** Some anti-cheat and DRM implementations rely on `ptrace` to work, including Easy Anti-Cheat and Ubisoft Connect under Wine. Setting this parameter to `2` or higher might prevent games using these solutions from launching.

## hidepid

> **This article or section needs expansion.** **Reason:** [Linux 5.8 implemented private instances](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0fb5ce62c5920b6e0a8a061f2fe80e0403281e10) and new values for `hidepid=`. Systemd picked it up with v247 (`ProtectProc`, `ProcSubset`, `DynamicUser`) for service configuration. [#ptrace scope](kernel-hardening.md#ptrace-scope) can be used globally. (Discuss in [Talk:Security](https://wiki.archlinux.org/title/Talk:Security))

> **The factual accuracy of this article or section is disputed.** **Reason:** Enabling `hidepid` globally is not a supported way of operation by [systemd](../Systemd.md), nor does it have any practical improvements security-wise when systemd is running as service manager. [\[15\]](https://github.com/systemd/systemd/issues/29893#issuecomment-1798030108) (Discuss in [Talk:Security](https://wiki.archlinux.org/title/Talk:Security))

> **Warning:**
> - This may cause issues for certain applications like an application running in a sandbox and [Xorg](../Xorg.md) (see workaround).
> - This causes issues with [D-Bus](../D-Bus.md), [Polkit](../Polkit.md), [PulseAudio](../PulseAudio.md) and [bluetooth](../Bluetooth.md) when using [systemd](https://archlinux.org/packages/?name=systemd) > 237.64-1.

The kernel has the ability to hide other users' processes, normally accessible via `/proc`, from unprivileged users by mounting the `proc` file system with the `hidepid=` and `gid=` options documented in <https://docs.kernel.org/filesystems/proc.html>.

This greatly complicates an intruder's task of gathering information about running processes, whether some daemon runs with elevated privileges, whether other user runs some sensitive program, whether other users run any program at all, makes it impossible to learn whether any user runs a specific program (given the program does not reveal itself by its behavior), and, as an additional bonus, poorly written programs passing sensitive information via program arguments are now protected against local eavesdroppers.

The `proc` [group](../Users_and_groups.md#system-groups), provided by the [filesystem](https://archlinux.org/packages/?name=filesystem) package, acts as a whitelist of users authorized to learn other users' process information. If users or services need access to `/proc/<pid>` directories beyond their own, [add them to the group](../Users_and_groups.md#group-management).

For example, to hide process information from other users except those in the `proc` group:

`/etc/fstab`
```
proc	/proc	proc	nosuid,nodev,noexec,hidepid=2,gid=proc	0	0
```

For user sessions to work correctly, an exception needs to be added for *systemd-logind*:

`/etc/systemd/system/systemd-logind.service.d/hidepid.conf`
```
[Service]
SupplementaryGroups=proc
```

## Restricting module loading

The default Arch kernel has `CONFIG_MODULE_SIG_ALL` enabled, which signs all kernel modules built as part of the [linux](https://archlinux.org/packages/?name=linux) package. This allows the kernel to only load modules signed with a valid key, i.e. out-of-tree modules compiled locally or provided by packages such as [nvidia-open](https://archlinux.org/packages/?name=nvidia-open) cannot be loaded. You can use `modinfo` to verify currently loaded modules have signatures; verifying the signatures by hand is slightly more involved [\[16\]](https://unix.stackexchange.com/a/496800).

Kernel module loading can be restricted by setting the `module.sig_enforce=1` [kernel parameter](../Kernel_parameters.md). More information can be found in the [kernel documentation](https://docs.kernel.org/admin-guide/module-signing.html).

Further, unneeded individual modules can be [blacklisted](../Kernel_module.md#blacklisting), see [secureblue](https://github.com/secureblue/secureblue/blob/live/files/system/usr/lib/modprobe.d/secureblue.conf) for examples.

Automatic module loading by the kernel can be hardened by restricting [capabilities](../Capabilities.md) with [sysctl](../Sysctl.md#restrict-capabilities-for-usermode-helpers).

## Disable loading modules

Some security vulnerabilities like [Copy Fail](https://copy.fail/) are in kernel modules that most users do not need. Disabling the loading of all extraneous modules can prevent such vulnerabilities from being exploited. For this to be viable, your kernel must usually be in a stable state, meaning that it typically does not need to load any more modules once the system has fully started. If and when your kernel reaches that state, you can toggle [modules_disabled](https://docs.kernel.org/admin-guide/sysctl/kernel.html#modules-disabled) to irreversibly disable loading and unloading modules until the next reboot.

## Disable kexec

Kexec allows replacing the current running kernel.

`/etc/sysctl.d/70-kexec-restrict.conf`
```
kernel.kexec_load_disabled = 1
```

> **Tip:** Kexec is disabled (`CONFIG_KEXEC` unset[\[17\]](https://gitlab.archlinux.org/archlinux/packaging/packages/linux-hardened/-/blob/main/config.x86_64?ref_type=heads#L353)) in [linux-hardened](https://archlinux.org/packages/?name=linux-hardened).

## Kernel lockdown mode

Linux supports an optional [lockdown feature](https://mjg59.dreamwidth.org/55105.html), intended to strengthen the boundary between UID 0 (root) and the kernel. When enabled some applications may cease to work which rely on low-level access to either hardware or the kernel.

To use lockdown, its LSM must be initialized and a lockdown mode must be set.

All [officially supported kernels](../Kernel.md#officially-supported-kernels) initialize the LSM, but none of them enforce any lockdown mode.

> **Tip:** Initialized LSMs can be verified by running `cat /sys/kernel/security/lsm`.

Lockdown has two modes of operation:

- `integrity`: kernel features that allow userland to modify the running kernel are disabled (e.g. kexec, bpf).
- `confidentiality`: kernel features that allow userland to extract confidential information from the kernel are also disabled.

It is recommended to use `integrity`, unless your specific threat model dictates otherwise.

To enable kernel lockdown at runtime, run:

```
# echo mode > /sys/kernel/security/lockdown
```

To enable kernel lockdown on boot, use the [kernel parameter](../Kernel_parameters.md) `lockdown=mode`.

> **Note:**
> - Kernel lockdown cannot be disabled at runtime.
> - Kernel lockdown disables [hibernation](../Power_management/Suspend_and_hibernate.md#hibernation).
> - Versions \<6.17 of the [kernel_lockdown(7)](https://man.archlinux.org/man/kernel_lockdown.7) man page incorrectly state that "lockdown will be automatically enabled if the system boots in EFI Secure Boot mode". This is not the behaviour of the upstream kernel, nor Arch's packaged [kernels](../Kernel.md).

See also [kernel_lockdown(7)](https://man.archlinux.org/man/kernel_lockdown.7).

## Linux Kernel Runtime Guard (LKRG)

[LKRG](https://www.openwall.com/lkrg/) ([lkrg-dkms](https://aur.archlinux.org/packages/lkrg-dkms/) (AUR)) is a kernel module which performs integrity checking of the kernel and detection of exploit attempts.

## Disable emergency shell

> **The factual accuracy of this article or section is disputed.** **Reason:** Masking `emergency.target` and `emergency.service` will have no effect on those units being added to the initramfs and run in early userspace. Even with them in the initramfs, mkinitcpio's systemd hook locks the root account[\[18\]](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio/-/commit/375bf0c6bfa139100b40ac0ad21b8a5379df7877)[\[19\]](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio/-/commit/e6c96788413dbd753d608dc007407027cb0b3507) for "security reasons" (see [FS#70408](https://bugs.archlinux.org/task/70408)). The solution for the issue in the linked article, if even needed, would be to prevent `rescue.target`, `rescue.service`, `emergency.target` and `emergency.service` from being added to the initramfs image. (Discuss in [Talk:Security](https://wiki.archlinux.org/title/Talk:Security))

The emergency shell is used to interactively troubleshoot the machine during the boot process. However, it is also a gadget that an attacker can use to access secure resources such as the TPM. See [this article](https://pulsesecurity.co.nz/advisories/tpm-luks-bypass) for a practical example. The difficulty of attacks can be increased by disabling the emergency shell, at the tradeoff of removing a tool to troubleshoot early boot failures.

To disable the emergency shell, See [systemd#Disable emergency mode on remote machine](../Systemd.md#disable-emergency-mode-on-remote-machine).

## Disable unprivileged user namespaces

[user_namespaces(7)](https://man.archlinux.org/man/user_namespaces.7) is a Linux feature that allows users (especially unprivileged users) to become limited root in their own user namespaces. Unprivileged user namespaces are useful for rootless containers and [sandboxing applications](sandboxing-applications.md), but this feature also increases the attack surface for local privilege escalation; see [AppArmor's Wiki](https://gitlab.com/apparmor/apparmor/-/wikis/unprivileged_userns_restriction) and [FS#36969](https://bugs.archlinux.org/task/36969).

However, alternatives to unprivileged user namespaces (such as [setuid](storage.md#suid-and-sgid-files) executables, or IPC with a privileged daemon) might be more insecure and have a larger attack surface, so there are some trade-offs. Disabling this feature can break some [sandboxing applications](sandboxing-applications.md) such as [bubblewrap](sandboxing-applications.md#bubblewrap), [nsjail](https://archlinux.org/packages/?name=nsjail), and [rootless podman](../Podman.md#rootless-podman). [Chromium](../Chromium.md) based applications need a SUID bit for `chrome-sandbox` to work with this feature disabled.

There is no easy way in the upstream kernel to prevent unprivileged users from using this feature, so Arch Linux applies [a patch](https://github.com/archlinux/linux/commit/ba7ed06f76e8f258578069593faced505dca159b) to all [officially supported kernels](../Kernel.md#officially-supported-kernels), which introduces a `kernel.unprivileged_userns_clone` [sysctl](../Sysctl.md) to toggle it. Unprivileged user namespaces usage is enabled by default in all [officially supported kernels](../Kernel.md#officially-supported-kernels) except for [linux-hardened](https://archlinux.org/packages/?name=linux-hardened).

Disabling unprivileged user namespaces:

- use the [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) kernel, which disables unprivileged user namespaces by default, or
- set the `kernel.unprivileged_userns_clone` [sysctl](../Sysctl.md) to `0`.
