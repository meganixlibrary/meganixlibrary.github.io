---
title: "systemd.sysusers"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.sysusers"
license: "MIT"
options: 1
---

# systemd.sysusers

## `systemd.sysusers.enable`

If enabled, users are created with systemd-sysusers instead of with the custom `update-users-groups.pl` script.

Note: This is experimental.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/sysusers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/sysusers.nix)
