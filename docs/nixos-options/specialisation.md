---
title: "specialisation"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=specialisation"
license: "MIT"
options: 3
---

# specialisation

## `specialisation`

Additional configurations to build. If `inheritParentConfig` is true, the system will be based on the overall system configuration.

To switch to a specialised configuration (e.g. `fewJobsManyCores`) at runtime, run:

```
sudo /run/current-system/specialisation/fewJobsManyCores/bin/switch-to-configuration test
```

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ fewJobsManyCores.configuration = { nix.settings = { core = 0; max-jobs = 1; }; }; }
```

**Declared in:** [nixos/modules/system/activation/specialisation.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/activation/specialisation.nix)

## `specialisation.<name>.configuration`

Arbitrary NixOS configuration.

Anything you can add to a normal NixOS configuration, you can add here, including imports and config values, although nested specialisations will be ignored.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/activation/specialisation.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/activation/specialisation.nix)

## `specialisation.<name>.inheritParentConfig`

Include the entire system's configuration. Set to false to make a completely differently configured system.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/activation/specialisation.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/activation/specialisation.nix)
