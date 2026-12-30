---
title: "services.systembus-notify"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.systembus-notify"
license: "MIT"
options: 1
---

# services.systembus-notify

## `services.systembus-notify.enable`

Whether to enable System bus notification support

WARNING: enabling this option (while convenient) should *not* be done on a machine where you do not trust the other users as it allows any other local user to DoS your session by spamming notifications .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/systembus-notify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/systembus-notify.nix)
