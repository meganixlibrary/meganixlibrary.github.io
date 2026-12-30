---
title: "services.tinyproxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tinyproxy"
license: "MIT"
options: 7
---

# services.tinyproxy

## `services.tinyproxy.enable`

Whether to enable Tinyproxy daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)

## `services.tinyproxy.package`

The tinyproxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tinyproxy
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)

## `services.tinyproxy.settings`

Configuration for [tinyproxy](https://tinyproxy.github.io/).

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Port 8888;
  Listen 127.0.0.1;
  Timeout 600;
  Allow 127.0.0.1;
  Anonymous = ['"Host"' '"Authorization"'];
  ReversePath = '"/example/" "http://www.example.com/"';
}
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)

## `services.tinyproxy.settings.Anonymous`

If an `Anonymous` keyword is present, then anonymous proxying is enabled. The headers listed with `Anonymous` are allowed through, while all others are denied. If no Anonymous keyword is present, then all headers are allowed through. You must include quotes around the headers.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)

## `services.tinyproxy.settings.Filter`

Tinyproxy supports filtering of web sites based on URLs or domains. This option specifies the location of the file containing the filter rules, one rule per line.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)

## `services.tinyproxy.settings.Listen`

Specify which address to listen to.

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)

## `services.tinyproxy.settings.Port`

Specify which port to listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8888
```

**Declared in:** [nixos/modules/services/networking/tinyproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinyproxy.nix)
