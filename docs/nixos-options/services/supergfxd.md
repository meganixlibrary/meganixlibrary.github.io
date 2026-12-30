---
title: "services.supergfxd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.supergfxd"
license: "MIT"
options: 2
---

# services.supergfxd

## `services.supergfxd.enable`

Whether to enable the supergfxd service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/supergfxd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/supergfxd.nix)

## `services.supergfxd.settings`

The content of /etc/supergfxd.conf. See <https://gitlab.com/asus-linux/supergfxctl/#config-options-etcsupergfxdconf>.

**Type:** `null or JSON value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/supergfxd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/supergfxd.nix)
