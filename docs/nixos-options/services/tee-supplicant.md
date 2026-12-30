---
title: "services.tee-supplicant"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tee-supplicant"
license: "MIT"
options: 5
---

# services.tee-supplicant

## `services.tee-supplicant.enable`

Whether to enable OP-TEE userspace supplicant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tee-supplicant](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tee-supplicant)

## `services.tee-supplicant.package`

The optee-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.optee-client
```

**Declared in:** [nixos/modules/services/misc/tee-supplicant](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tee-supplicant)

## `services.tee-supplicant.pluginPath`

The directory where plugins will be loaded from on startup.

**Type:** `absolute path`

**Default:**

```nix
"/run/current-system/sw/lib/tee-supplicant/plugins"
```

**Declared in:** [nixos/modules/services/misc/tee-supplicant](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tee-supplicant)

## `services.tee-supplicant.reeFsParentPath`

The directory where the secure filesystem will be stored in the rich execution environment (REE FS).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/tee"
```

**Declared in:** [nixos/modules/services/misc/tee-supplicant](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tee-supplicant)

## `services.tee-supplicant.trustedApplications`

A list of full paths to trusted applications that will be loaded at runtime by tee-supplicant.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/tee-supplicant](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tee-supplicant)
