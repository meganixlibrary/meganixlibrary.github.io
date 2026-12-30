---
title: "services.zeronsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zeronsd"
license: "MIT"
options: 7
---

# services.zeronsd

## `services.zeronsd.servedNetworks`

ZeroTier Networks to start zeronsd instances for.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  a8a2c3c10c1a68de = {
    settings = {
      token = "/var/lib/zeronsd/apitoken";
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)

## `services.zeronsd.servedNetworks.<name>.package`

The zeronsd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zeronsd
```

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)

## `services.zeronsd.servedNetworks.<name>.settings`

Settings for zeronsd

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)

## `services.zeronsd.servedNetworks.<name>.settings.domain`

Domain under which ZeroTier records will be available.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"home.arpa"
```

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)

## `services.zeronsd.servedNetworks.<name>.settings.log_level`

Log Level.

**Type:** `one of "off", "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"warn"
```

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)

## `services.zeronsd.servedNetworks.<name>.settings.token`

Path to a file containing the API Token for ZeroTier Central.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)

## `services.zeronsd.servedNetworks.<name>.settings.wildcard`

Whether to serve a wildcard record for ZeroTier Nodes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/zeronsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronsd.nix)
