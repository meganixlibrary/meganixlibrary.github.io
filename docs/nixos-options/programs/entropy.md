---
title: "programs.entropy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.entropy"
license: "MIT"
options: 1
---

# programs.entropy

## `programs.entropy.enable`

Enables the Entropy keyboard configurator and sets up necessary udev rules for Vial-QMK/RMK compatible devices. This allows configuring programmable keyboards without root privileges. Ensure your user is a member of the 'plugdev' group after enabling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/ergohaven-entropy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ergohaven-entropy.nix)
