---
title: "services.atd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.atd"
license: "MIT"
options: 2
---

# services.atd

## `services.atd.enable`

Whether to enable the `at` daemon, a command scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/scheduling/atd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/atd.nix)

## `services.atd.allowEveryone`

Whether to make `/var/spool/at{jobs,spool}` writeable by everyone (and sticky). This is normally not needed since the `at` commands are setuid/setgid `atd`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/scheduling/atd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/atd.nix)
