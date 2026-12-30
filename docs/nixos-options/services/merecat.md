---
title: "services.merecat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.merecat"
license: "MIT"
options: 2
---

# services.merecat

## `services.merecat.enable`

Whether to enable Merecat HTTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/merecat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/merecat.nix)

## `services.merecat.settings`

Merecat configuration. Refer to `merecat(8)` for details on supported values.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  directory = "/srv/www";
  hostname = "localhost";
  port = 8080;
  virtual-host = true;
}
```

**Declared in:** [nixos/modules/services/web-servers/merecat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/merecat.nix)
