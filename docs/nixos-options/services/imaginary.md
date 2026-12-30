---
title: "services.imaginary"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.imaginary"
license: "MIT"
options: 5
---

# services.imaginary

## `services.imaginary.enable`

Whether to enable imaginary image processing microservice.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/imaginary.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/imaginary.nix)

## `services.imaginary.address`

Bind address. Corresponds to the `-a` flag. Set to `""` to bind to all addresses.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/networking/imaginary.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/imaginary.nix)

## `services.imaginary.port`

Bind port. Corresponds to the `-p` flag.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8088
```

**Declared in:** [nixos/modules/services/networking/imaginary.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/imaginary.nix)

## `services.imaginary.settings`

Command line arguments passed to the imaginary executable, stripped of the prefix `-`. See upstream's [README](https://github.com/h2non/imaginary#command-line-usage) for all options.

**Type:** `open submodule of attribute set of (boolean or signed integer or non-empty (list of string) or string)`

**Declared in:** [nixos/modules/services/networking/imaginary.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/imaginary.nix)

## `services.imaginary.settings.return-size`

Return the image size in the HTTP headers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/imaginary.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/imaginary.nix)
