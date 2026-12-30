---
title: "services.zeronet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zeronet"
license: "MIT"
options: 7
---

# services.zeronet

## `services.zeronet.enable`

Whether to enable zeronet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)

## `services.zeronet.package`

The zeronet-conservancy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zeronet-conservancy
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)

## `services.zeronet.fileserverPort`

Zeronet fileserver port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
12261
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)

## `services.zeronet.port`

Optional zeronet web UI port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
43110
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)

## `services.zeronet.settings`

`zeronet.conf` configuration. Refer to <https://zeronet.readthedocs.io/en/latest/faq/#is-it-possible-to-use-a-configuration-file> for details on supported values;

**Type:** `attribute set of attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ global.tor = enable; }
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)

## `services.zeronet.tor`

Use TOR for zeronet traffic where possible.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)

## `services.zeronet.torAlways`

Use TOR for all zeronet traffic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/zeronet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zeronet.nix)
