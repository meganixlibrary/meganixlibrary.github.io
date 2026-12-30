---
title: "services.nullidentdmod"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nullidentdmod"
license: "MIT"
options: 2
---

# services.nullidentdmod

## `services.nullidentdmod.enable`

Whether to enable the nullidentdmod identd daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nullidentdmod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nullidentdmod.nix)

## `services.nullidentdmod.userid`

User ID to return. Set to null to return a random string each time.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/services/networking/nullidentdmod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nullidentdmod.nix)
