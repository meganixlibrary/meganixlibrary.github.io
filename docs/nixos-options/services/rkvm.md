---
title: "services.rkvm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rkvm"
license: "MIT"
options: 14
---

# services.rkvm

## `services.rkvm.enable`

Whether to enable rkvm, a Virtual KVM switch for Linux machines.

**Type:** `boolean`

**Default:**

```nix
config.services.rkvm.server.enable || config.services.rkvm.client.enable
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.package`

The rkvm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rkvm
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.client.enable`

Whether to enable the rkvm client daemon (input receiver).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.client.settings`

Structured client daemon configuration

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.client.settings.certificate`

TLS ceritficate path.

> **Note:** This should be generated with `rkvm-certificate-gen`.

**Type:** `absolute path`

**Default:**

```nix
"/etc/rkvm/certificate.pem"
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.client.settings.password`

Shared secret token to authenticate the client. Make sure this matches your server's config.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.client.settings.server`

An RKVM server's internet socket address, either IPv4 or IPv6.

**Type:** `string`

**Example:**

```nix
"192.168.0.123:5258"
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.enable`

Whether to enable the rkvm server daemon (input transmitter).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.settings`

Structured server daemon configuration

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.settings.certificate`

TLS certificate path.

> **Note:** This should be generated with `rkvm-certificate-gen`.

**Type:** `absolute path`

**Default:**

```nix
"/etc/rkvm/certificate.pem"
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.settings.key`

TLS key path.

> **Note:** This should be generated with `rkvm-certificate-gen`.

**Type:** `absolute path`

**Default:**

```nix
"/etc/rkvm/key.pem"
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.settings.listen`

An internet socket address to listen on, either IPv4 or IPv6.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:5258"
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.settings.password`

Shared secret token to authenticate the client. Make sure this matches your client's config.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)

## `services.rkvm.server.settings.switch-keys`

A key list specifying a host switch combination.

*A list of key names is available in <https://github.com/htrefil/rkvm/blob/master/switch-keys.md>.*

**Type:** `list of string`

**Default:**

```nix
[
  "left-alt"
  "left-ctrl"
]
```

**Declared in:** [nixos/modules/services/misc/rkvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rkvm.nix)
