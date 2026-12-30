---
title: "services.saned"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.saned"
license: "MIT"
options: 2
---

# services.saned

## `services.saned.enable`

Enable saned network daemon for remote connection to scanners.

saned would be run from `scanner` user; to allow access to hardware that doesn't have `scanner` group you should add needed groups to this user.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `services.saned.extraConfig`

Extra saned configuration lines.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"192.168.0.0/24"
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)
