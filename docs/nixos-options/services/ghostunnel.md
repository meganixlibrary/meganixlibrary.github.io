---
title: "services.ghostunnel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ghostunnel"
license: "MIT"
options: 17
---

# services.ghostunnel

## `services.ghostunnel.enable`

Whether to enable ghostunnel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.package`

The ghostunnel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ghostunnel
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers`

Server mode ghostunnels (TLS listener -> plain TCP/UNIX target)

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.allowAll`

If true, allow all clients, do not check client cert subject.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.allowCN`

Allow client if common name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.allowDNS`

Allow client if DNS subject alternative name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.allowOU`

Allow client if organizational unit name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.allowURI`

Allow client if URI subject alternative name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.cacert`

Path to CA bundle file (PEM/X509). Uses system trust store if `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.cert`

Path to certificate (PEM with certificate chain).

Not required if `keystore` is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.disableAuthentication`

Disable client authentication, no client certificate will be required.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.extraArguments`

Extra arguments to pass to `ghostunnel server`

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.key`

Path to certificate private key (PEM with private key).

Not required if `keystore` is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.keystore`

Path to keystore (combined PEM with cert/key, or PKCS12 keystore).

NB: storepass is not supported because it would expose credentials via `/proc/*/cmdline`.

Specify this or `cert` and `key`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.listen`

Address and port to listen on (can be HOST:PORT, unix:PATH).

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.target`

Address to forward connections to (can be HOST:PORT or unix:PATH).

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)

## `services.ghostunnel.servers.<name>.unsafeTarget`

If set, does not limit target to localhost, 127.0.0.1, \[::1\], or UNIX sockets.

This is meant to protect against accidental unencrypted traffic on untrusted networks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ghostunnel.nix)
