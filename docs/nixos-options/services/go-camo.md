---
title: "services.go-camo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.go-camo"
license: "MIT"
options: 7
---

# services.go-camo

## `services.go-camo.enable`

Whether to enable go-camo service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)

## `services.go-camo.extraOptions`

Extra options passed to the go-camo command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)

## `services.go-camo.keyFile`

A file containing the HMAC key to use for signing URLs. The file can contain any string. Can be generated using "openssl rand -base64 18 > the_file".

**Type:** `absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)

## `services.go-camo.listen`

Address:Port to bind to for HTTP (default: 0.0.0.0:8080).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)

## `services.go-camo.sslCert`

Path to TLS certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)

## `services.go-camo.sslKey`

Path to TLS private key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)

## `services.go-camo.sslListen`

Address:Port to bind to for HTTPS.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/go-camo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-camo.nix)
