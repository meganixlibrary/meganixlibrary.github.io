---
title: "services.cpupower-gui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cpupower-gui"
license: "MIT"
options: 1
---

# services.cpupower-gui

## `services.cpupower-gui.enable`

Enables dbus/systemd service needed by cpupower-gui. These services are responsible for retrieving and modifying cpu power saving settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/cpupower-gui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/cpupower-gui.nix)
