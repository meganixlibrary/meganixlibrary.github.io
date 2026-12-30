---
title: "programs.gphoto2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.gphoto2"
license: "MIT"
options: 1
---

# programs.gphoto2

## `programs.gphoto2.enable`

Whether to configure system to use gphoto2. To grant digital camera access to a user, the user must be part of the camera group: `users.users.alice.extraGroups = ["camera"];`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/gphoto2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gphoto2.nix)
