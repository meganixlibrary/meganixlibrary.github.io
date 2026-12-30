---
title: "services.openwebrx"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openwebrx"
license: "MIT"
options: 2
---

# services.openwebrx

## `services.openwebrx.enable`

Whether to enable OpenWebRX Web interface for Software-Defined Radios on http://localhost:8073.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/openwebrx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/openwebrx.nix)

## `services.openwebrx.package`

The openwebrx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openwebrx
```

**Declared in:** [nixos/modules/services/web-apps/openwebrx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/openwebrx.nix)
