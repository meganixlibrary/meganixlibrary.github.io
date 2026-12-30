---
title: "services.miniupnpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.miniupnpd"
license: "MIT"
options: 6
---

# services.miniupnpd

## `services.miniupnpd.enable`

Whether to enable MiniUPnP daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/miniupnpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/miniupnpd.nix)

## `services.miniupnpd.appendConfig`

Configuration lines appended to the MiniUPnP config.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/miniupnpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/miniupnpd.nix)

## `services.miniupnpd.externalInterface`

Name of the external interface.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/miniupnpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/miniupnpd.nix)

## `services.miniupnpd.internalIPs`

The IP address ranges to listen on.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.1.1/24"
  "enp1s0"
]
```

**Declared in:** [nixos/modules/services/networking/miniupnpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/miniupnpd.nix)

## `services.miniupnpd.natpmp`

Whether to enable NAT-PMP support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/miniupnpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/miniupnpd.nix)

## `services.miniupnpd.upnp`

Whether to enable UPNP support.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/miniupnpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/miniupnpd.nix)
