---
title: "services.pdnsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pdnsd"
license: "MIT"
options: 5
---

# services.pdnsd

## `services.pdnsd.enable`

Whether to enable pdnsd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pdnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdnsd.nix)

## `services.pdnsd.cacheDir`

Directory holding the pdnsd cache

**Type:** `string`

**Default:**

```nix
"/var/cache/pdnsd"
```

**Declared in:** [nixos/modules/services/networking/pdnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdnsd.nix)

## `services.pdnsd.extraConfig`

Extra configuration directives that should be added to `pdnsd.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pdnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdnsd.nix)

## `services.pdnsd.globalConfig`

Global configuration that should be added to the global directory of `pdnsd.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pdnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdnsd.nix)

## `services.pdnsd.serverConfig`

Server configuration that should be added to the server directory of `pdnsd.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pdnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdnsd.nix)
