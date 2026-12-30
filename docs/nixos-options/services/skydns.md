---
title: "services.skydns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.skydns"
license: "MIT"
options: 10
---

# services.skydns

## `services.skydns.enable`

Whether to enable skydns service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.package`

The skydns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.skydns
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.address`

Skydns address to bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:53"
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.domain`

Skydns default domain if not specified by etcd config.

**Type:** `string`

**Default:**

```nix
"skydns.local."
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.etcd.caCert`

Skydns path of TLS certificate authority public key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.etcd.machines`

Skydns list of etcd endpoints to connect to.

**Type:** `list of string`

**Default:**

```nix
[
  "http://127.0.0.1:2379"
]
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.etcd.tlsKey`

Skydns path of TLS client certificate - private key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.etcd.tlsPem`

Skydns path of TLS client certificate - public key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.extraConfig`

Skydns attribute set of extra config options passed as environment variables.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)

## `services.skydns.nameservers`

Skydns list of nameservers to forward DNS requests to when not authoritative for a domain.

**Type:** `list of string`

**Default:**

```nix
map (n: n + ":53") config.networking.nameservers
```

**Example:**

```nix
[
  "8.8.8.8:53"
  "8.8.4.4:53"
]
```

**Declared in:** [nixos/modules/services/networking/skydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/skydns.nix)
