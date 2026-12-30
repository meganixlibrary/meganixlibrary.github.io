---
title: "services.pykms"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pykms"
license: "MIT"
options: 8
---

# services.pykms

## `services.pykms.enable`

Whether to enable the PyKMS service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.package`

The pykms package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pykms
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.extraArgs`

Additional arguments

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.listenAddress`

The IP address on which to listen.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.logLevel`

How much to log

**Type:** `one of "CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG", "MININFO"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.memoryLimit`

How much memory to use at most.

**Type:** `string`

**Default:**

```nix
"64M"
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.openFirewallPort`

Whether the listening port should be opened automatically.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)

## `services.pykms.port`

The port on which to listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1688
```

**Declared in:** [nixos/modules/services/misc/pykms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pykms.nix)
