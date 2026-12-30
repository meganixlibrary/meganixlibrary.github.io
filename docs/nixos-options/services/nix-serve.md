---
title: "services.nix-serve"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nix-serve"
license: "MIT"
options: 7
---

# services.nix-serve

## `services.nix-serve.enable`

Whether to enable nix-serve, the standalone Nix binary cache server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)

## `services.nix-serve.package`

The nix-serve package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix-serve
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)

## `services.nix-serve.bindAddress`

IP address where nix-serve will bind its listening socket.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)

## `services.nix-serve.extraParams`

Extra command line parameters for nix-serve.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)

## `services.nix-serve.openFirewall`

Open ports in the firewall for nix-serve.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)

## `services.nix-serve.port`

Port number where nix-serve will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)

## `services.nix-serve.secretKeyFile`

The path to the file used for signing derivation data. Generate with:

```
nix-store --generate-binary-cache-key key-name secret-key-file public-key-file
```

For more details see `nix-store(1)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/nix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nix-serve.nix)
