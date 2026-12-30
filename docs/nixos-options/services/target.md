---
title: "services.target"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.target"
license: "MIT"
options: 2
---

# services.target

## `services.target.enable`

Whether to enable the kernel's LIO iscsi target.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/iscsi/target.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/target.nix)

## `services.target.config`

Content of /etc/target/saveconfig.json This file is normally read and written by targetcli

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/iscsi/target.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/target.nix)
