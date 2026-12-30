---
title: "services.vnstat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vnstat"
license: "MIT"
options: 3
---

# services.vnstat

## `services.vnstat.enable`

Whether to enable update of network usage statistics via vnstatd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/vnstat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vnstat.nix)

## `services.vnstat.package`

The vnstat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vnstat
```

**Declared in:** [nixos/modules/services/monitoring/vnstat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vnstat.nix)

## `services.vnstat.settings`

Configuration for vnstat. Refer to \[https://humdi.net/vnstat/man/vnstat.conf.html\] or `vnstat.conf(5)` for more information.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  AlwaysAddNewInterfaces = 1;
}
```

**Declared in:** [nixos/modules/services/monitoring/vnstat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vnstat.nix)
