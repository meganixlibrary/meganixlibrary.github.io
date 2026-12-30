---
title: "programs.sharing"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.sharing"
license: "MIT"
options: 1
---

# programs.sharing

## `programs.sharing.enable`

Whether to enable sharing, a CLI tool for sharing files.

Note that it will opens the 7478 port for TCP in the firewall, which is needed for it to function properly .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/sharing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/sharing.nix)
