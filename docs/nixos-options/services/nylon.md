---
title: "services.nylon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nylon"
license: "MIT"
options: 10
---

# services.nylon

## `services.nylon.<name>.enable`

Enables nylon as a running service upon activation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.acceptInterface`

Tell nylon which interface to listen for client requests on, default is "lo".

**Type:** `string`

**Default:**

```nix
"lo"
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.allowedIPRanges`

Allowed client IP ranges are evaluated first, defaults to ARIN IPv4 private ranges: \[ "192.168.0.0/16" "127.0.0.0/8" "172.16.0.0/12" "10.0.0.0/8" \]

**Type:** `list of string`

**Default:**

```nix
[
  "192.168.0.0/16"
  "127.0.0.1/8"
  "172.16.0.1/12"
  "10.0.0.0/8"
]
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.bindInterface`

Tell nylon which interface to use as an uplink, default is "enp3s0f0".

**Type:** `string`

**Default:**

```nix
"enp3s0f0"
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.deniedIPRanges`

Denied client IP ranges, these gets evaluated after the allowed IP ranges, defaults to all IPv4 addresses: \[ "0.0.0.0/0" \] To block all other access than the allowed.

**Type:** `list of string`

**Default:**

```nix
[
  "0.0.0.0/0"
]
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.logging`

Enable logging, default is no logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.name`

The name of this nylon instance.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.nrConnections`

The number of allowed simultaneous connections to the daemon, default 10.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.port`

What port to listen for client requests, default is 1080.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1080
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)

## `services.nylon.<name>.verbosity`

Enable verbose output, default is to not be verbose.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nylon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nylon.nix)
