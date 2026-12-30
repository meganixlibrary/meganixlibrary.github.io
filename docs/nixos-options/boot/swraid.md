---
title: "boot.swraid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.swraid"
license: "MIT"
options: 2
---

# boot.swraid

## `boot.swraid.enable`

Whether to enable support for Linux MD RAID arrays.

When this is enabled, mdadm will be added to the system path, and MD RAID arrays will be detected and activated automatically, both in stage-1 (initramfs) and in stage-2 (the final NixOS system).

This should be enabled if you want to be able to access and/or boot from MD RAID arrays. `nixos-generate-config` should detect it correctly in the standard installation procedure.

**Type:** `boolean`

**Default:**

```nix
"`true` if stateVersion is older than 23.11"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/swraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/swraid.nix)

## `boot.swraid.mdadmConf`

Contents of `/etc/mdadm.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/tasks/swraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/swraid.nix)
