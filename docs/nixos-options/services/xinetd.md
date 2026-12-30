---
title: "services.xinetd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xinetd"
license: "MIT"
options: 12
---

# services.xinetd

## `services.xinetd.enable`

Whether to enable the xinetd super-server daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.extraDefaults`

Additional configuration lines added to the default section of xinetd's configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services`

A list of services provided by xinetd.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.extraConfig`

Extra configuration-lines added to the section of the service.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.flags`

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.name`

Name of the service.

**Type:** `string`

**Example:**

```nix
"login"
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.port`

Port number of the service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
123
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.protocol`

Protocol of the service. Usually `tcp` or `udp`.

**Type:** `string`

**Default:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.server`

Path of the program that implements the service.

**Type:** `string`

**Example:**

```nix
"/foo/bin/ftpd"
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.serverArgs`

Command-line arguments for the server program.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.unlisted`

Whether this server is listed in `/etc/services`. If so, the port number can be omitted.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)

## `services.xinetd.services.*.user`

User account for the service

**Type:** `string`

**Default:**

```nix
"nobody"
```

**Declared in:** [nixos/modules/services/networking/xinetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xinetd.nix)
