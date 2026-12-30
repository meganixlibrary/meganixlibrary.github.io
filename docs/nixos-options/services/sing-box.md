---
title: "services.sing-box"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sing-box"
license: "MIT"
options: 3
---

# services.sing-box

## `services.sing-box.enable`

Whether to enable sing-box universal proxy platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sing-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sing-box.nix)

## `services.sing-box.package`

The sing-box package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sing-box
```

**Declared in:** [nixos/modules/services/networking/sing-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sing-box.nix)

## `services.sing-box.settings`

The sing-box configuration, see <https://sing-box.sagernet.org/configuration/> for documentation.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/sing-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sing-box.nix)
