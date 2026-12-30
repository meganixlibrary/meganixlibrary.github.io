---
title: "programs.clash-verge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.clash-verge"
license: "MIT"
options: 6
---

# programs.clash-verge

## `programs.clash-verge.enable`

Whether to enable Clash Verge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/clash-verge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/clash-verge.nix)

## `programs.clash-verge.package`

The clash-verge package to use. Available options are clash-verge-rev and clash-nyanpasu, both are forks of the original clash-verge project.

**Type:** `package`

**Default:**

```nix
pkgs.clash-verge-rev
```

**Declared in:** [nixos/modules/programs/clash-verge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/clash-verge.nix)

## `programs.clash-verge.autoStart`

Whether to enable Clash Verge auto launch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/clash-verge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/clash-verge.nix)

## `programs.clash-verge.group`

The group to grant access to clash-verge-rev's service socket.

For better security, you should set a group that only contains users who need to access clash-verge-rev's service socket.

**Type:** `string`

**Default:**

```nix
"users"
```

**Example:**

```nix
"wheel"
```

**Declared in:** [nixos/modules/programs/clash-verge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/clash-verge.nix)

## `programs.clash-verge.serviceMode`

Whether to enable Service Mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/clash-verge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/clash-verge.nix)

## `programs.clash-verge.tunMode`

Whether to set the capabilities required for TUN mode.

Without these capabilities, Clash Verge's DNS settings will not work in TUN mode.

When enabled, reverse path filtering will be set to loose instead of strict.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/clash-verge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/clash-verge.nix)
