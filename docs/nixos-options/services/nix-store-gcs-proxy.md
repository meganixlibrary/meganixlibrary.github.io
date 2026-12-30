---
title: "services.nix-store-gcs-proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nix-store-gcs-proxy"
license: "MIT"
options: 4
---

# services.nix-store-gcs-proxy

## `services.nix-store-gcs-proxy`

An attribute set describing an HTTP to GCS proxy that allows us to use GCS bucket via HTTP protocol.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/nix-store-gcs-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-store-gcs-proxy.nix)

## `services.nix-store-gcs-proxy.<name>.enable`

Whether to enable proxy for this bucket

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nix-store-gcs-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-store-gcs-proxy.nix)

## `services.nix-store-gcs-proxy.<name>.address`

The address of the proxy.

**Type:** `string`

**Example:**

```nix
"localhost:3000"
```

**Declared in:** [nixos/modules/services/networking/nix-store-gcs-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-store-gcs-proxy.nix)

## `services.nix-store-gcs-proxy.<name>.bucketName`

Name of Google storage bucket

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"my-bucket-name"
```

**Declared in:** [nixos/modules/services/networking/nix-store-gcs-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-store-gcs-proxy.nix)
