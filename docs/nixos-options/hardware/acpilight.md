---
title: "hardware.acpilight"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.acpilight"
license: "MIT"
options: 1
---

# hardware.acpilight

## `hardware.acpilight.enable`

Whether to enable acpilight. This will allow brightness control via the supplied xbacklight binary from users in the video group. Contrary to what the name suggests, this *will* work without a running X server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/acpilight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/acpilight.nix)
