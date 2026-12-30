---
title: "services.fireqos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fireqos"
license: "MIT"
options: 2
---

# services.fireqos

## `services.fireqos.enable`

Whether to enable FireQOS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/fireqos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fireqos.nix)

## `services.fireqos.config`

The FireQOS configuration.

**Type:** `strings concatenated with "\n"`

**Example:**

```nix
''
  interface wlp3s0 world-in input rate 10mbit ethernet
    class web commit 50kbit
      match tcp ports 80,443
  
  interface wlp3s0 world-out input rate 10mbit ethernet
    class web commit 50kbit
      match tcp ports 80,443
''
```

**Declared in:** [nixos/modules/services/networking/fireqos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fireqos.nix)
