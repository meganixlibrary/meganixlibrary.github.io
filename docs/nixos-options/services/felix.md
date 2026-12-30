---
title: "services.felix"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.felix"
license: "MIT"
options: 4
---

# services.felix

## `services.felix.enable`

Whether to enable the Apache Felix OSGi service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/felix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/felix.nix)

## `services.felix.bundles`

List of bundles that should be activated on startup

**Type:** `list of package`

**Default:**

```nix
[ pkgs.felix_remoteshell ]
```

**Declared in:** [nixos/modules/services/misc/felix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/felix.nix)

## `services.felix.group`

Group account under which Apache Felix runs.

**Type:** `string`

**Default:**

```nix
"osgi"
```

**Declared in:** [nixos/modules/services/misc/felix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/felix.nix)

## `services.felix.user`

User account under which Apache Felix runs.

**Type:** `string`

**Default:**

```nix
"osgi"
```

**Declared in:** [nixos/modules/services/misc/felix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/felix.nix)
