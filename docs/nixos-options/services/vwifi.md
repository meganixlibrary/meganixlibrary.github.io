---
title: "services.vwifi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vwifi"
license: "MIT"
options: 17
---

# services.vwifi

## `services.vwifi.package`

The vwifi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vwifi
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.client.enable`

Whether to enable vwifi client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.client.extraArgs`

Extra arguments to pass to vwifi-client. You can use this if you want to bring the radios up using vwifi-client instead of at boot.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--number"
  "3"
]
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.client.serverAddress`

The address of the server. If set to null, will try to use the vsock protocol. Note that this assumes that the server is spawned on the host and passed through to QEMU, with something like:

-device vhost-vsock-pci,id=vwifi0,guest-cid=42

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.client.serverPort`

The server port port. Set to null if we should leave it unset.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.client.spy`

Whether to enable spy mode, useful for wireless monitors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.module.enable`

Whether to enable mac80211_hwsim module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.module.macPrefix`

The prefix for MAC addresses to use, without the trailing ':'. If one radio is created, you can specify the whole MAC address here. The default is defined in vwifi/src/config.h.

**Type:** `string matching the pattern ^(([0-9A-Fa-f]{2}:){0,5}[0-9A-Fa-f]{2})$`

**Default:**

```nix
"74:F8:F6"
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.module.numRadios`

The number of virtual radio interfaces to create.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.enable`

Whether to enable vwifi server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.extraArgs`

Extra arguments to pass to vwifi-server. You can use this for things including changing the ports or inducing packet loss.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--lost-packets"
]
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.openFirewall`

Whether to enable opening the firewall for the TCP and spy ports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.ports.control`

The control interface port. Set to null if we should leave it unset.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.ports.spy`

The spy interface port. Set to null if we should leave it unset.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.ports.tcp`

The TCP server port. Set to null if we should leave it unset.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.ports.vhost`

The vhost port. Set to null if we should leave it unset.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)

## `services.vwifi.server.vsock.enable`

Whether to enable vsock kernel module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vwifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vwifi.nix)
