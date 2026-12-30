---
title: "services.robustirc-bridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.robustirc-bridge"
license: "MIT"
options: 2
---

# services.robustirc-bridge

## `services.robustirc-bridge.enable`

Whether to enable RobustIRC bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/robustirc-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/robustirc-bridge.nix)

## `services.robustirc-bridge.extraFlags`

Extra flags passed to the `robustirc-bridge` command. See [RobustIRC Documentation](https://robustirc.net/docs/adminguide.html#_bridge) or `robustirc-bridge(1)` for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-network robustirc.net"
]
```

**Declared in:** [nixos/modules/services/networking/robustirc-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/robustirc-bridge.nix)
