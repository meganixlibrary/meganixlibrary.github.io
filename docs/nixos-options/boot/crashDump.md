---
title: "boot.crashDump"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.crashDump"
license: "MIT"
options: 3
---

# boot.crashDump

## `boot.crashDump.enable`

If enabled, NixOS will set up a kernel that will boot on crash, and leave the user in systemd rescue to be able to save the crashed kernel dump at /proc/vmcore. It also activates the NMI watchdog.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/misc/crashdump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/crashdump.nix)

## `boot.crashDump.kernelParams`

Parameters that will be passed to the kernel kexec-ed on crash.

**Type:** `list of string`

**Default:**

```nix
[
  "1"
  "boot.shell_on_fail"
]
```

**Declared in:** [nixos/modules/misc/crashdump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/crashdump.nix)

## `boot.crashDump.reservedMemory`

The amount of memory reserved for the crashdump kernel. If you choose a too high value, dmesg will mention "crashkernel reservation failed".

**Type:** `string`

**Default:**

```nix
"128M"
```

**Declared in:** [nixos/modules/misc/crashdump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/crashdump.nix)
