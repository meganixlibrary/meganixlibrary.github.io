---
title: "services.packagekit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.packagekit"
license: "MIT"
options: 3
---

# services.packagekit

## `services.packagekit.enable`

Whether to enable PackageKit, a cross-platform D-Bus abstraction layer for installing software. Software utilizing PackageKit can install software regardless of the package manager .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/packagekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/packagekit.nix)

## `services.packagekit.settings`

Additional settings passed straight through to PackageKit.conf

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/packagekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/packagekit.nix)

## `services.packagekit.vendorSettings`

Additional settings passed straight through to Vendor.conf

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/packagekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/packagekit.nix)
