---
title: "services.zerotierone"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zerotierone"
license: "MIT"
options: 5
---

# services.zerotierone

## `services.zerotierone.enable`

Whether to enable ZeroTierOne.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/zerotierone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerotierone.nix)

## `services.zerotierone.package`

The zerotierone package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zerotierone
```

**Declared in:** [nixos/modules/services/networking/zerotierone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerotierone.nix)

## `services.zerotierone.joinNetworks`

List of ZeroTier Network IDs to join on startup. Note that networks are only ever joined, but not automatically left after removing them from the list. To remove networks, use the ZeroTier CLI: `zerotier-cli leave <network-id>`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "a8a2c3c10c1a68de"
]
```

**Declared in:** [nixos/modules/services/networking/zerotierone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerotierone.nix)

## `services.zerotierone.localConf`

Optional configuration to be written to the Zerotier JSON-based local.conf. If set, the configuration will be symlinked to `/var/lib/zerotier-one/local.conf` at build time. To understand the configuration format, refer to <https://docs.zerotier.com/config/#local-configuration-options>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  settings = {
    allowTcpFallbackRelay = false;
  };
}
```

**Declared in:** [nixos/modules/services/networking/zerotierone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerotierone.nix)

## `services.zerotierone.port`

Network port used by ZeroTier.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9993
```

**Declared in:** [nixos/modules/services/networking/zerotierone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zerotierone.nix)
