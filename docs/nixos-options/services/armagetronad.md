---
title: "services.armagetronad"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.armagetronad"
license: "MIT"
options: 10
---

# services.armagetronad

## `services.armagetronad.servers`

Armagetron server definitions.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.enable`

Whether to enable armagetronad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.package`

The armagetronad-dedicated package to use. Ensure that you use a derivation which contains the path `bin/armagetronad-dedicated`.

**Type:** `package`

**Default:**

```nix
pkgs.armagetronad-dedicated
```

**Example:**

```nix
pkgs.armagetronad."0.2.9-sty+ct+ap".dedicated
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.dns`

DNS address to use for this server. Optional.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.host`

Host to listen on. Used for SERVER_IP.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.name`

The name of this server.

**Type:** `string`

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.openFirewall`

Set to true to open the configured UDP port for Armagetron Advanced.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.port`

Port to listen on. Used for SERVER_PORT.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4534
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.roundSettings`

Armagetron Advanced server per-round configuration. Refer to: <https://wiki.armagetronad.org/index.php?title=Console_Commands> or `armagetronad-dedicated --doc` for a list.

This attrset is used to populate `everytime.cfg`; see: <https://wiki.armagetronad.org/index.php/Configuration_Files>

**Type:** `attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SAY = [
    "Hosted on NixOS"
    "https://nixos.org"
    "iD Tech High Rubber rul3z!! Happy New Year 2008!!1"
  ];
}
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)

## `services.armagetronad.servers.<name>.settings`

Armagetron Advanced server rules configuration. Refer to: <https://wiki.armagetronad.org/index.php?title=Console_Commands> or `armagetronad-dedicated --doc` for a list.

This attrset is used to populate `settings_custom.cfg`; see: <https://wiki.armagetronad.org/index.php/Configuration_Files>

**Type:** `attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CYCLE_RUBBER = 40;
}
```

**Declared in:** [nixos/modules/services/games/armagetronad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/armagetronad.nix)
