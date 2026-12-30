---
title: "programs.feedbackd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.feedbackd"
license: "MIT"
options: 3
---

# programs.feedbackd

## `programs.feedbackd.enable`

Whether to enable the feedbackd D-BUS service and udev rules.

Your user needs to be in the `feedbackd` group to trigger effects .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/feedbackd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/feedbackd.nix)

## `programs.feedbackd.package`

The feedbackd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.feedbackd
```

**Declared in:** [nixos/modules/programs/feedbackd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/feedbackd.nix)

## `programs.feedbackd.theme-package`

The feedbackd-device-themes package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.feedbackd-device-themes
```

**Declared in:** [nixos/modules/programs/feedbackd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/feedbackd.nix)
