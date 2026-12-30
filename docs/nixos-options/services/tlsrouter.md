---
title: "services.tlsrouter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tlsrouter"
license: "MIT"
options: 7
---

# services.tlsrouter

## `services.tlsrouter.enable`

Whether to enable TLS SNI router.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)

## `services.tlsrouter.package`

The tlsrouter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tlsrouter
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)

## `services.tlsrouter.helloTimeout`

How long to wait for the start of the TLS handshake.

**Type:** `string`

**Default:**

```nix
"3s"
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)

## `services.tlsrouter.listen`

Set the listen address.

**Type:** `string`

**Default:**

```nix
":443"
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)

## `services.tlsrouter.routes`

TLSRouter requires a configuration that tells it what backend to use for a given hostname

**Type:** `attribute set of (submodule)`

**Example:**

```nix
{
  # Basic hostname -> backend mapping
  "go.universe.tf".backend = "localhost:1234";

  # DNS wildcards are understood as well.
  "*.go.universe.tf".backend = "1.2.3.4:8080";

  # DNS wildcards can go anywhere in name.
  "google.*".backend = "10.20.30.40:443";

  # RE2 regexes are also available
  "/(alpha|beta|gamma)\\.mon(itoring)?\\.dave\\.tf/".backend = "100.200.100.200:443";

  # If your backend supports HAProxy's PROXY protocol, you can enable
  # it to receive the real client ip:port.
  "fancy.backend" = {
    backend = "2.3.4.5:443";
    proxy = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)

## `services.tlsrouter.routes.<name>.backend`

Backend address

**Type:** `non-empty string`

**Example:**

```nix
"localhost:1234"
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)

## `services.tlsrouter.routes.<name>.proxy`

If your backend supports HAProxy's PROXY protocol, you can enable it to receive the real client ip:port

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tlsrouter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tlsrouter.nix)
