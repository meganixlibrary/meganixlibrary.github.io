---
title: "services.userborn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.userborn"
license: "MIT"
options: 5
---

# services.userborn

## `services.userborn.enable`

Whether to enable userborn.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/userborn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/userborn.nix)

## `services.userborn.package`

The userborn package to use.

**Type:** `package`

**Default:**

```nix
pkgs.userborn
```

**Declared in:** [nixos/modules/services/system/userborn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/userborn.nix)

## `services.userborn.importLegacyState`

Whether to include one-shot migration services that import the state left behind by the perl activation script (`update-users-groups.pl`), so id and subid allocations survive the switch to userborn.

Disable this if you want to keep the migration tooling out of your system closure.

**Type:** `boolean`

**Default:**

```nix
!config.services.userborn.static
```

**Declared in:** [nixos/modules/services/system/userborn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/userborn.nix)

## `services.userborn.passwordFilesLocation`

The location of the original password files.

If this is not `/etc`, the files are symlinked from this location to `/etc`.

The primary motivation for this is an immutable `/etc`, where we cannot write the files directly to `/etc`.

However this can also serve other use cases, e.g. when `/etc` is on a `tmpfs`.

The subid files are an exception: `newuidmap` rejects symlinks, so they are bind-mounted into `/etc` instead of being symlinked.

**Type:** `string`

**Default:**

```nix
if immutableEtc && !config.services.userborn.static then "/var/lib/nixos" else "/etc"
```

**Declared in:** [nixos/modules/services/system/userborn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/userborn.nix)

## `services.userborn.static`

Whether to generate the password files at build time and store them directly in the system closure, without requiring any services at boot time.

This is STRICTLY intended for embedded appliance images that only have system users with manually managed static user IDs, and CANNOT be used with generation updates.

WARNING: In this mode, you MUST statically manage user IDs yourself, carefully. Beware, UID reuse is a serious security issue and it's your responsibility to avoid it over the entire lifetime of the system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/userborn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/userborn.nix)
