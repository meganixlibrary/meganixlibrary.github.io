---
title: "services.nar-serve"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nar-serve"
license: "MIT"
options: 7
---

# services.nar-serve

## `services.nar-serve.enable`

Whether to enable serving NAR file contents via HTTP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)

## `services.nar-serve.package`

The nar-serve package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nar-serve
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)

## `services.nar-serve.cacheURL`

Binary cache URL to connect to.

The URL format is compatible with the nix remote url style, such as:

- http://, https:// for binary caches via HTTP or HTTPS
- s3:// for binary caches stored in Amazon S3
- gs:// for binary caches stored in Google Cloud Storage

**Type:** `string`

**Default:**

```nix
"https://cache.nixos.org/"
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)

## `services.nar-serve.domain`

When set, enables the feature of serving \<nar-hash>.\<domain> on top of \<domain>/nix/store/\<nar-hash>-\<pname>.

Useful to preview static websites where paths are absolute.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)

## `services.nar-serve.maxConcurrency`

How many requests can walk an archive at the same time.

Decompressing a NAR up to the wanted file is the whole cost of a request, thus this is what bounds the CPU use of the service. Requests over the limit wait for a free slot, they are not refused.

Zero does not limit anything.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)

## `services.nar-serve.metricsAddress`

Address to serve Prometheus metrics from, as `host:port`.

The metrics get their own listener, thus they can stay on an address that is not the one the service answers the world from.

An empty string does not serve metrics.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"127.0.0.1:9464"
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)

## `services.nar-serve.port`

Port number where nar-serve will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8383
```

**Declared in:** [nixos/modules/services/networking/nar-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nar-serve.nix)
