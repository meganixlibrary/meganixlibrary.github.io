---
title: "services.distccd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.distccd"
license: "MIT"
options: 12
---

# services.distccd

## `services.distccd.enable`

Whether to enable distccd, a distributed C/C++ compiler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.package`

The distcc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.distcc
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.allowedClients`

Client IPs which are allowed to connect to distccd in CIDR notation.

Anyone who can connect to the distccd server can run arbitrary commands on that system as the distcc user, therefore you should use this judiciously.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
]
```

**Example:**

```nix
[
  "127.0.0.1"
  "192.168.0.0/24"
  "10.0.0.0/24"
]
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.jobTimeout`

Maximum duration, in seconds, of a single compilation request.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.logLevel`

Set the minimum severity of error that will be included in the log file. Useful if you only want to see error messages rather than an entry for each connection.

**Type:** `null or one of "critical", "error", "warning", "notice", "info", "debug"`

**Default:**

```nix
"warning"
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.maxJobs`

Maximum number of tasks distccd should execute at lib.any time.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.nice`

Niceness of the compilation tasks.

**Type:** `null or integer between -20 and 19 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.openFirewall`

Opens the specified TCP port for distcc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.port`

The TCP port which distccd will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3632
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.stats.enable`

Whether to enable statistics reporting via HTTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.stats.port`

The TCP port which the distccd statistics HTTP server will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3633
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)

## `services.distccd.zeroconf`

Whether to register via mDNS/DNS-SD

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/distccd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/distccd.nix)
