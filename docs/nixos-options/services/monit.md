---
title: "services.monit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.monit"
license: "MIT"
options: 2
---

# services.monit

## `services.monit.enable`

Whether to enable Monit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/monit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/monit.nix)

## `services.monit.config`

monitrc content

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/monit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/monit.nix)
