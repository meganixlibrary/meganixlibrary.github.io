---
title: "hardware.tuxedo-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.tuxedo-rs"
license: "MIT"
options: 2
---

# hardware.tuxedo-rs

## `hardware.tuxedo-rs.enable`

Whether to enable Rust utilities for interacting with hardware from TUXEDO Computers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuxedo-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuxedo-rs.nix)

## `hardware.tuxedo-rs.tailor-gui.enable`

Whether to enable tailor-gui, an alternative to TUXEDO Control Center, written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuxedo-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuxedo-rs.nix)
