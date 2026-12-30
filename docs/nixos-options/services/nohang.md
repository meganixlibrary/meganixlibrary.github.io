---
title: "services.nohang"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nohang"
license: "MIT"
options: 3
---

# services.nohang

## `services.nohang.enable`

Whether to enable nohang, a daemon that keeps system responsiveness when Linux is out of memory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/nohang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nohang.nix)

## `services.nohang.package`

The nohang package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nohang
```

**Declared in:** [nixos/modules/services/system/nohang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nohang.nix)

## `services.nohang.configPath`

Configuration file to use with nohang. The default and desktop example configurations in the nohang repository can be used by setting this to "basic" or "desktop" (which is the default). Otherwise, you can set it to the path of a custom configuration file.

**Type:** `one of "basic", "desktop" or absolute path`

**Default:**

```nix
"desktop"
```

**Example:**

```nix
./my-nohang-config.conf
```

**Declared in:** [nixos/modules/services/system/nohang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nohang.nix)
