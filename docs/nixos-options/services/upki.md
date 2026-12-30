---
title: "services.upki"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.upki"
license: "MIT"
options: 4
---

# services.upki

## `services.upki.enable`

Whether to enable upki certificate infrastructure cache updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/upki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/upki.nix)

## `services.upki.package`

The upki package to use.

**Type:** `package`

**Default:**

```nix
pkgs.upki
```

**Declared in:** [nixos/modules/programs/upki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/upki.nix)

## `services.upki.interval`

How often to update the upki cache.

**Type:** `string`

**Default:**

```nix
"2h"
```

**Example:**

```nix
"1h"
```

**Declared in:** [nixos/modules/programs/upki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/upki.nix)

## `services.upki.settings`

Settings written to the upki config file.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cache-dir = "/var/cache/upki";
  revocation.fetch-url = "https://upki.rustls.dev/revocation/";
}
```

**Declared in:** [nixos/modules/programs/upki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/upki.nix)
