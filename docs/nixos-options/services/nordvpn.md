---
title: "services.nordvpn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nordvpn"
license: "MIT"
options: 4
---

# services.nordvpn

## `services.nordvpn.enable`

Whether to enable Enable NordVPN.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nordvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nordvpn.nix)

## `services.nordvpn.package`

The nordvpn package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nordvpn
```

**Declared in:** [nixos/modules/services/networking/nordvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nordvpn.nix)

## `services.nordvpn.group`

The Group that owns the `nordvpnd` systemd process. If overriding the default, a group with the same name must exist.

**Type:** `string`

**Default:**

```nix
"nordvpn"
```

**Declared in:** [nixos/modules/services/networking/nordvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nordvpn.nix)

## `services.nordvpn.user`

The User that owns the `nordvpnd` systemd process. If overriding the default, a user with the same name must exist.

**Type:** `string`

**Default:**

```nix
"nordvpn"
```

**Declared in:** [nixos/modules/services/networking/nordvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nordvpn.nix)
