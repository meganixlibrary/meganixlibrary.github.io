---
title: "services.atalkd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.atalkd"
license: "MIT"
options: 4
---

# services.atalkd

## `services.atalkd.enable`

Whether to enable the AppleTalk daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/atalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atalkd.nix)

## `services.atalkd.configFile`

Optional path to a custom `atalkd.conf` file. When set, this overrides the generated configuration from `services.atalkd.interfaces`.

**Type:** `null or absolute path`

**Default:**

```nix
"/nix/store/xxx-atalkd.conf"
```

**Declared in:** [nixos/modules/services/networking/atalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atalkd.nix)

## `services.atalkd.interfaces`

Per-interface configuration for atalkd.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/atalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atalkd.nix)

## `services.atalkd.interfaces.<name>.config`

Optional configuration string for this interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/atalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atalkd.nix)
