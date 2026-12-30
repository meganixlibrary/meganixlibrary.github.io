---
title: "services.zerobin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zerobin"
license: "MIT"
options: 7
---

# services.zerobin

## `services.zerobin.enable`

Whether to enable 0bin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)

## `services.zerobin.dataDir`

Path to the 0bin data directory

**Type:** `string`

**Default:**

```nix
"/var/lib/zerobin"
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)

## `services.zerobin.extraConfig`

Extra configuration to be appended to the 0bin config file (see <https://0bin.readthedocs.org/en/latest/en/options.html>)

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  MENU = (
  ('Home', '/'),
  )
  COMPRESSED_STATIC_FILE = True
''
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)

## `services.zerobin.group`

The group 0bin should run as

**Type:** `string`

**Default:**

```nix
"zerobin"
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)

## `services.zerobin.listenAddress`

The address zerobin should listen to

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)

## `services.zerobin.listenPort`

The port zerobin should listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Example:**

```nix
1357
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)

## `services.zerobin.user`

The user 0bin should run as

**Type:** `string`

**Default:**

```nix
"zerobin"
```

**Declared in:** [nixos/modules/services/networking/zerobin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerobin.nix)
