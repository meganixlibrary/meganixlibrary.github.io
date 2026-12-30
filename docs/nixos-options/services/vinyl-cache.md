---
title: "services.vinyl-cache"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vinyl-cache"
license: "MIT"
options: 15
---

# services.vinyl-cache

## `services.vinyl-cache.enable`

Whether to enable Vinyl Cache.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.enableConfigCheck`

Whether to enable checking the config during build time.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.enableFileLogging`

Whether to enable file based logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.package`

The vinyl-cache package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vinyl-cache
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.config`

Verbatim default.vcl configuration.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.extraCommandLine`

Command line switches for vinyld (run 'vinyld -?' to get list of options)

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-s malloc,256M"
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.extraModules`

Vinyl Cache modules (except 'std').

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen`

Accept for client requests on the specified listen addresses.

**Type:** `list of (submodule)`

**Default:**

```nix
[ { address="*"; port=6081; } ]
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.address`

If given an IP address, it can be a host name ("localhost"), an IPv4 dotted-quad ("127.0.0.1") or an IPv6 address enclosed in square brackets ("\[::1\]").

(VCL4.1 and higher) If given an absolute Path ("/path/to/listen.sock") or "@" followed by the name of an abstract socket ("@myvinyld") accept connections on a Unix domain socket.

The user, group and mode sub-arguments may be used to specify the permissions of the socket file. These sub-arguments do not apply to abstract sockets.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.group`

Group name who owns the socket file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.mode`

Permission of the socket file (3-digit octal value).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.name`

Name is referenced in logs. If name is not specified, 'a0', 'a1', etc. is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.port`

The port to use for IP sockets. If port is not specified, port 80 (http) is used.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.proto`

PROTO can be 'HTTP' (the default) or 'PROXY'. Both version 1 and 2 of the proxy protocol can be used.

**Type:** `one of "HTTP", "PROXY"`

**Default:**

```nix
"HTTP"
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)

## `services.vinyl-cache.listen.*.user`

User name who owns the socket file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/vinyl-cache/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/vinyl-cache/default.nix)
