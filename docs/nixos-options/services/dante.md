---
title: "services.dante"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dante"
license: "MIT"
options: 2
---

# services.dante

## `services.dante.enable`

Whether to enable Dante SOCKS proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dante.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dante.nix)

## `services.dante.config`

Contents of Dante's configuration file. NOTE: user.privileged, user.unprivileged and logoutput are set by the service.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/networking/dante.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dante.nix)
