---
title: "services.alps"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.alps"
license: "MIT"
options: 3
---

# services.alps

## `services.alps.enable`

Whether to enable alps.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/alps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/alps.nix)

## `services.alps.package`

The alps package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alps
```

**Declared in:** [nixos/modules/services/web-apps/alps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/alps.nix)

## `services.alps.settings`

The ALPS configuration, see <https://github.com/migadu/alps/blob/main/docs/CONFIGURATION.md> for documentation.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/alps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/alps.nix)
