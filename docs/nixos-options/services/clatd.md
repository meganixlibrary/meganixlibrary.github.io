---
title: "services.clatd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.clatd"
license: "MIT"
options: 4
---

# services.clatd

## `services.clatd.enable`

Whether to enable clatd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/clatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/clatd.nix)

## `services.clatd.enableNetworkManagerIntegration`

Whether to enable NetworkManager integration.

**Type:** `boolean`

**Default:**

```nix
"config.networking.networkmanager.enable"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/clatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/clatd.nix)

## `services.clatd.package`

The clatd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clatd
```

**Declared in:** [nixos/modules/services/networking/clatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/clatd.nix)

## `services.clatd.settings`

Configuration of clatd. See [clatd Documentation](https://github.com/toreanderson/clatd/blob/master/README.pod#configuration).

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  plat-prefix = "64:ff9b::/96";
}
```

**Declared in:** [nixos/modules/services/networking/clatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/clatd.nix)
