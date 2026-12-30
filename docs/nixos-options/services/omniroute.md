---
title: "services.omniroute"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.omniroute"
license: "MIT"
options: 5
---

# services.omniroute

## `services.omniroute.enable`

Whether to enable OmniRoute AI gateway.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/omniroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/omniroute.nix)

## `services.omniroute.package`

The omniroute package to use.

**Type:** `package`

**Default:**

```nix
pkgs.omniroute
```

**Declared in:** [nixos/modules/services/web-apps/omniroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/omniroute.nix)

## `services.omniroute.environmentFiles`

Additional files that are passed as environment variables. Useful for secrets.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/omniroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/omniroute.nix)

## `services.omniroute.settings`

Freeform attribute where all environment variables that OmniRoute supports can be set. A full list is found at [ENVIRONMENT.md](https://github.com/diegosouzapw/OmniRoute/blob/main/docs/reference/ENVIRONMENT.md)

**Type:** `open submodule of attribute set of (null or ((string or absolute path or package) or (boolean or signed integer) convertible to it))`

**Declared in:** [nixos/modules/services/web-apps/omniroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/omniroute.nix)

## `services.omniroute.settings.OMNIROUTE_SHOW_LOG`

Whether to expose the service logs to the system journal.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/omniroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/omniroute.nix)
