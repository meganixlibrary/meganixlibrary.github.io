---
title: "services.docuum"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.docuum"
license: "MIT"
options: 5
---

# services.docuum

## `services.docuum.enable`

Whether to enable docuum daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/docuum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/docuum.nix)

## `services.docuum.deletionChunkSize`

Removes specified quantity of images at a time.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/services/admin/docuum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/docuum.nix)

## `services.docuum.keep`

Prevents deletion of images for which repository:tag matches the specified regex.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "^my-image"
]
```

**Declared in:** [nixos/modules/services/admin/docuum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/docuum.nix)

## `services.docuum.minAge`

Sets the minimum age of images to be considered for deletion.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1d"
```

**Declared in:** [nixos/modules/services/admin/docuum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/docuum.nix)

## `services.docuum.threshold`

Threshold for deletion in bytes, like `10 GB`, `10 GiB`, `10GB` or percentage-based thresholds like `50%`

**Type:** `string`

**Default:**

```nix
"10 GB"
```

**Example:**

```nix
"50%"
```

**Declared in:** [nixos/modules/services/admin/docuum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/docuum.nix)
