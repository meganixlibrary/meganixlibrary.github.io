---
title: "programs.turbovnc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.turbovnc"
license: "MIT"
options: 1
---

# programs.turbovnc

## `programs.turbovnc.ensureHeadlessSoftwareOpenGL`

Whether to set up NixOS such that TurboVNC's built-in software OpenGL implementation works.

This will enable [`hardware.graphics.enable`](../hardware/graphics.md#hardwaregraphicsenable) so that OpenGL programs can find Mesa's llvmpipe drivers.

Setting this option to `false` does not mean that software OpenGL won't work; it may still work depending on your system configuration.

This option is also intended to generate warnings if you are using some configuration that's incompatible with using headless software OpenGL in TurboVNC.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/turbovnc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/turbovnc.nix)
