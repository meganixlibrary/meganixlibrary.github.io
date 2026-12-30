---
title: "services.bpftune"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bpftune"
license: "MIT"
options: 2
---

# services.bpftune

## `services.bpftune.enable`

Whether to enable bpftune BPF driven auto-tuning.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/bpftune.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/bpftune.nix)

## `services.bpftune.package`

The bpftune package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bpftune
```

**Declared in:** [nixos/modules/services/system/bpftune.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/bpftune.nix)
