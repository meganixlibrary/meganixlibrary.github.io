---
title: "services.vdr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vdr"
license: "MIT"
options: 7
---

# services.vdr

## `services.vdr.enable`

Whether to enable VDR, a video disk recorder.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)

## `services.vdr.enableLirc`

Whether to enable LIRC.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)

## `services.vdr.package`

The vdr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vdr
```

**Example:**

```nix
wrapVdr.override { plugins = with pkgs.vdrPlugins; [ hello ]; }
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)

## `services.vdr.extraArguments`

Additional command line arguments to pass to VDR.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)

## `services.vdr.group`

Group under which the VDRvdr service runs.

**Type:** `string`

**Default:**

```nix
"vdr"
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)

## `services.vdr.user`

User under which the VDR service runs.

**Type:** `string`

**Default:**

```nix
"vdr"
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)

## `services.vdr.videoDir`

Recording directory

**Type:** `absolute path`

**Default:**

```nix
"/srv/vdr/video"
```

**Declared in:** [nixos/modules/services/hardware/vdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/vdr.nix)
