---
title: "<imports = [ pkgs.ghostunnel.services.default ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.ghostunnel.services.default%20%5D%3E"
license: "MIT"
options: 16
---

# \<imports = \[ pkgs.ghostunnel.services.default \]>

## `<imports = [ pkgs.ghostunnel.services.default ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.package`

Package to use for ghostunnel

**Type:** `package`

**Default:**

```nix
"The ghostunnel package that provided this module."
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.allowAll`

If true, allow all clients, do not check client cert subject.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.allowCN`

Allow client if common name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.allowDNS`

Allow client if DNS subject alternative name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.allowOU`

Allow client if organizational unit name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.allowURI`

Allow client if URI subject alternative name appears in the list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.cacert`

Path to CA bundle file (PEM/X509). Uses system trust store if `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.cert`

Path to certificate (PEM with certificate chain).

Not required if `keystore` is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.disableAuthentication`

Disable client authentication, no client certificate will be required.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.extraArguments`

Extra arguments to pass to `ghostunnel server`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.key`

Path to certificate private key (PEM with private key).

Not required if `keystore` is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.keystore`

Path to keystore (combined PEM with cert/key, or PKCS12 keystore).

NB: storepass is not supported because it would expose credentials via `/proc/*/cmdline`.

Specify this or `cert` and `key`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.listen`

Address and port to listen on (can be HOST:PORT, unix:PATH).

**Type:** `string`

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.target`

Address to forward connections to (can be HOST:PORT or unix:PATH).

**Type:** `string`

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)

## `<imports = [ pkgs.ghostunnel.services.default ]>.ghostunnel.unsafeTarget`

If set, does not limit target to localhost, 127.0.0.1, \[::1\], or UNIX sockets.

This is meant to protect against accidental unencrypted traffic on untrusted networks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [pkgs/by-name/gh/ghostunnel/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gh/ghostunnel/service.nix)
