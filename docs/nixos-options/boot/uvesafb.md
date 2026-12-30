---
title: "boot.uvesafb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.uvesafb"
license: "MIT"
options: 3
---

# boot.uvesafb

## `boot.uvesafb.enable`

Whether to enable uvesafb.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/uvesafb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uvesafb.nix)

## `boot.uvesafb.gfx-mode`

Screen resolution in modedb format. See [uvesafb](https://docs.kernel.org/fb/uvesafb.html) and [modedb](https://docs.kernel.org/fb/modedb.html) documentation for more details. The default value is a sensible default but may be not ideal for all setups.

**Type:** `string`

**Default:**

```nix
"1024x768-32"
```

**Declared in:** [nixos/modules/system/boot/uvesafb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uvesafb.nix)

## `boot.uvesafb.v86d.package`

Which v86d package to use with uvesafb

**Type:** `package`

**Default:**

```nix
''
  config.boot.kernelPackages.v86d.overrideAttrs (old: {
            hardeningDisable = [ "all" ];
          })''
```

**Declared in:** [nixos/modules/system/boot/uvesafb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uvesafb.nix)
