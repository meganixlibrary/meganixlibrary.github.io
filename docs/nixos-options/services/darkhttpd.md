---
title: "services.darkhttpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.darkhttpd"
license: "MIT"
options: 6
---

# services.darkhttpd

## `services.darkhttpd.enable`

Whether to enable DarkHTTPd web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/darkhttpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/darkhttpd.nix)

## `services.darkhttpd.address`

Address to listen on. Pass `all` to listen on all interfaces.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-servers/darkhttpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/darkhttpd.nix)

## `services.darkhttpd.extraArgs`

Additional configuration passed to the executable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/darkhttpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/darkhttpd.nix)

## `services.darkhttpd.hideServerId`

Don't identify the server type in headers or directory listings.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/darkhttpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/darkhttpd.nix)

## `services.darkhttpd.port`

Port to listen on. Pass 0 to let the system choose any free port for you.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Declared in:** [nixos/modules/services/web-servers/darkhttpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/darkhttpd.nix)

## `services.darkhttpd.rootDir`

Path from which to serve files.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-servers/darkhttpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/darkhttpd.nix)
