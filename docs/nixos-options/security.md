---
title: "security"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security"
license: "MIT"
options: 8
---

# security

More options under `security` are on their own pages: see [the list](index/_module-security.md#options-under-security).

## `security.enableWrappers`

Whether to enable SUID/SGID wrappers.

> **Warning:** ONLY DISABLE THIS OPTION IF YOU KNOW WHAT YOU'RE DOING.

A normal interactive NixOS system requires SUID/SGID wrappers (e.g. for PAM and sudo). Disabling them, thus will lock you out from your system.

Disabling the SUID/SGID binaries is useful for non-interactive systems (like a firewall appliance) to minimize the attack surface. In the future, this might become available for interactive systems as well (e.g. with systemd's [run0](https://www.freedesktop.org/software/systemd/man/latest/run0)).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.allowSimultaneousMultithreading`

Whether to allow SMT/hyperthreading. Disabling SMT means that only physical CPU cores will be usable at runtime, potentially at significant performance cost.

The primary motivation for disabling SMT is to mitigate the risk of leaking data between threads running on the same CPU core (due to e.g., shared caches). This attack vector is unproven.

Disabling SMT is a supplement to the L1 data cache flushing mitigation (see [`security.virtualisation.flushL1DataCache`](security/virtualisation.md#securityvirtualisationflushl1datacache)) versus malicious VM guests (SMT could "bring back" previously flushed data).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/misc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/misc.nix)

## `security.allowUserNamespaces`

Whether to allow creation of user namespaces.

The motivation for disabling user namespaces is the potential presence of code paths where the kernel's permission checking logic fails to account for namespacing, instead permitting a namespaced process to act outside the namespace with the same privileges as it would have inside it. This is particularly damaging in the common case of running as root within the namespace.

When user namespace creation is disallowed, attempting to create a user namespace fails with "no space left on device" (ENOSPC). root may re-enable user namespace creation at runtime.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/misc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/misc.nix)

## `security.forcePageTableIsolation`

Whether to force-enable the Page Table Isolation (PTI) Linux kernel feature even on CPU models that claim to be safe from Meltdown.

This hardening feature is most beneficial to systems that run untrusted workloads that rely on address space isolation for security.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/misc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/misc.nix)

## `security.lockKernelModules`

Disable kernel module loading once the system is fully initialised. Module loading is disabled until the next reboot. Problems caused by delayed module loading can be fixed by adding the module(s) in question to [`boot.kernelModules`](boot.md#bootkernelmodules).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/lock-kernel-modules.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/lock-kernel-modules.nix)

## `security.lsm`

A list of the LSMs to initialize in order.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/default.nix)

## `security.protectKernelImage`

Whether to prevent replacing the running kernel image.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/misc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/misc.nix)

## `security.wrapperDirSize`

Size limit for the /run/wrappers tmpfs. Look at [`mount(8)`](https://man.archlinux.org/man/mount.8), tmpfs size option, for the accepted syntax. WARNING: don't set to less than 64MB.

**Type:** `string`

**Default:**

```nix
"50%"
```

**Example:**

```nix
"10G"
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)
