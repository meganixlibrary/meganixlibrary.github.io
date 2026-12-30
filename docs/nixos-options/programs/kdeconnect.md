---
title: "programs.kdeconnect"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.kdeconnect"
license: "MIT"
options: 3
---

# programs.kdeconnect

## `programs.kdeconnect.enable`

Whether to enable kdeconnect.

Note that by default it will open the TCP and UDP ports from 1714 to 1764 as they are needed for it to function properly. See `openFirewall` to control this behavior. You can use the `package` to use `gnomeExtensions.gsconnect` as an alternative implementation if you use Gnome .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/kdeconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kdeconnect.nix)

## `programs.kdeconnect.package`

The kdeconnect-kde package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.kdePackages.kdeconnect-kde
```

**Example:**

```nix
gnomeExtensions.gsconnect
```

**Declared in:** [nixos/modules/programs/kdeconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kdeconnect.nix)

## `programs.kdeconnect.openFirewall`

Whether to open the required TCP and UDP ports (1714-1764) needed by KDE Connect.

**Type:** `boolean`

**Default:**

```nix
config.programs.kdeconnect.enable
```

**Declared in:** [nixos/modules/programs/kdeconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kdeconnect.nix)
