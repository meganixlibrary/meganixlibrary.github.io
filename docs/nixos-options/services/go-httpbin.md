---
title: "services.go-httpbin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.go-httpbin"
license: "MIT"
options: 5
---

# services.go-httpbin

## `services.go-httpbin.enable`

Whether to enable go-httpbin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/go-httpbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/go-httpbin.nix)

## `services.go-httpbin.package`

The go-httpbin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.go-httpbin
```

**Declared in:** [nixos/modules/services/web-apps/go-httpbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/go-httpbin.nix)

## `services.go-httpbin.settings`

Configuration of go-httpbin. See <https://github.com/mccutchen/go-httpbin#configuration> for a list of options.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Example:**

```nix
{
  HOST = "0.0.0.0";
  PORT = 8080;
}
```

**Declared in:** [nixos/modules/services/web-apps/go-httpbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/go-httpbin.nix)

## `services.go-httpbin.settings.HOST`

The host to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/go-httpbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/go-httpbin.nix)

## `services.go-httpbin.settings.PORT`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/go-httpbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/go-httpbin.nix)
