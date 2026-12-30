---
title: "services.freeradius"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.freeradius"
license: "MIT"
options: 4
---

# services.freeradius

## `services.freeradius.enable`

Whether to enable the freeradius server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/freeradius.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/freeradius.nix)

## `services.freeradius.package`

The freeradius package to use.

**Type:** `package`

**Default:**

```nix
pkgs.freeradius
```

**Declared in:** [nixos/modules/services/networking/freeradius.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/freeradius.nix)

## `services.freeradius.configDir`

The path of the freeradius server configuration directory.

**Type:** `absolute path`

**Default:**

```nix
"/etc/raddb"
```

**Declared in:** [nixos/modules/services/networking/freeradius.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/freeradius.nix)

## `services.freeradius.debug`

Whether to enable debug logging for freeradius (-xx option). This should not be left on, since it includes sensitive data such as passwords in the logs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/freeradius.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/freeradius.nix)
