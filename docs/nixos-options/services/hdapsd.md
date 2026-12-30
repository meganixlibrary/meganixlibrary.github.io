---
title: "services.hdapsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hdapsd"
license: "MIT"
options: 1
---

# services.hdapsd

## `services.hdapsd.enable`

Whether to enable Hard Drive Active Protection System Daemon, devices are detected and managed automatically by udev and systemd .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/hdaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/hdaps.nix)
