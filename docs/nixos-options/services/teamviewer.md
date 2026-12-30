---
title: "services.teamviewer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.teamviewer"
license: "MIT"
options: 2
---

# services.teamviewer

## `services.teamviewer.enable`

Whether to enable TeamViewer daemon & system package.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/teamviewer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/teamviewer.nix)

## `services.teamviewer.package`

The teamviewer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.teamviewer
```

**Declared in:** [nixos/modules/services/monitoring/teamviewer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/teamviewer.nix)
