---
title: "services.logkeys"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.logkeys"
license: "MIT"
options: 2
---

# services.logkeys

## `services.logkeys.enable`

Whether to enable logkeys, a keylogger service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/logkeys.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/logkeys.nix)

## `services.logkeys.device`

Use the given device as keyboard input event device instead of /dev/input/eventX default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/input/event15"
```

**Declared in:** [nixos/modules/services/misc/logkeys.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/logkeys.nix)
