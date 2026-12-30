---
title: "services.motioneye"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.motioneye"
license: "MIT"
options: 7
---

# services.motioneye

## `services.motioneye.enable`

Whether to enable motionEye.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)

## `services.motioneye.packages.ffmpeg`

The ffmpeg-headless package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ffmpeg-headless
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)

## `services.motioneye.packages.motion`

The motion package to use.

**Type:** `package`

**Default:**

```nix
pkgs.motion
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)

## `services.motioneye.packages.motioneye`

The motioneye package to use.

**Type:** `package`

**Default:**

```nix
pkgs.motioneye
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)

## `services.motioneye.group`

Group to run motionEye under.

**Type:** `string`

**Default:**

```nix
"motioneye"
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)

## `services.motioneye.settings`

Configuration to put in motioneye.conf. See <https://github.com/motioneye-project/motioneye/wiki/Configuration-File> for more details.

**Type:** `attribute set of string`

**Default:**

```nix
{
  conf_path = lib.mkDefault "/var/lib/motioneye/conf";
  run_path = lib.mkDefault "/run/motioneye";
  log_path = lib.mkDefault "/var/log/motioneye";
  media_path = lib.mkDefault "/var/lib/motioneye/media";
}
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)

## `services.motioneye.user`

User to run motionEye under.

**Type:** `string`

**Default:**

```nix
"motioneye"
```

**Declared in:** [nixos/modules/services/video/motioneye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/motioneye.nix)
