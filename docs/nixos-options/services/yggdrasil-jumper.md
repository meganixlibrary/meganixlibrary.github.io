---
title: "services.yggdrasil-jumper"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.yggdrasil-jumper"
license: "MIT"
options: 9
---

# services.yggdrasil-jumper

## `services.yggdrasil-jumper.enable`

Whether to enable the Yggdrasil Jumper system service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.package`

The yggdrasil-jumper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yggdrasil-jumper
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.appendListenAddresses`

Append Yggdrasil router configuration with listeners on loopback addresses (`127.0.0.1`) and preselected ports to support peering using client-server protocols like `quic` and `tls`.

See `Listen` option in Yggdrasil router configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.detectWireguard`

Control whether `settings.wireguard = true` should automatically provide CAP_NET_ADMIN capability and make the necessary packages available to Yggdrasil Jumper service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.extraArgs`

Extra command line arguments for Yggdrasil Jumper.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.extraConfig`

Configuration for Yggdrasil Jumper in plaintext.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  listen_port = 9999;
  whitelist = [
    "<IPv6 address of a remote node>"
  ];
''
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.logLevel`

Set logging verbosity for Yggdrasil Jumper.

**Type:** `one of "off", "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.retrieveListenAddresses`

Automatically retrieve listen addresses from the Yggdrasil router configuration.

See `yggdrasil_listen` option in Yggdrasil Jumper configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)

## `services.yggdrasil-jumper.settings`

Configuration for Yggdrasil Jumper as a Nix attribute set.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  listen_port = 9999;
  whitelist = [
    "<IPv6 address of a remote node>"
  ];
  wireguard = true;
}
```

**Declared in:** [nixos/modules/services/networking/yggdrasil-jumper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil-jumper.nix)
