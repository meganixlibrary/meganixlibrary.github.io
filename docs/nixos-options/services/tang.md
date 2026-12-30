---
title: "services.tang"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tang"
license: "MIT"
options: 4
---

# services.tang

## `services.tang.enable`

Whether to enable tang.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tang.nix)

## `services.tang.package`

The tang package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tang
```

**Declared in:** [nixos/modules/services/security/tang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tang.nix)

## `services.tang.ipAddressAllow`

Whitelist a list of address prefixes. Preferably, internal addresses should be used.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.1.0/24"
]
```

**Declared in:** [nixos/modules/services/security/tang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tang.nix)

## `services.tang.listenStream`

Addresses and/or ports on which tang should listen. For detailed syntax see ListenStream in [`systemd.socket(5)`](https://www.freedesktop.org/software/systemd/man/systemd.socket.html).

**Type:** `list of string`

**Default:**

```nix
[
  "7654"
]
```

**Example:**

```nix
[
  "198.168.100.1:7654"
  "[2001:db8::1]:7654"
  "7654"
]
```

**Declared in:** [nixos/modules/services/security/tang.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tang.nix)
