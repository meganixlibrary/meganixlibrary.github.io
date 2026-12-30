---
title: "services.reframe"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.reframe"
license: "MIT"
options: 3
---

# services.reframe

## `services.reframe.enable`

Whether to enable DRM/KMS based remote desktop for Linux that supports Wayland/NVIDIA/headless/login….

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/reframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/reframe.nix)

## `services.reframe.package`

The reframe package to use.

**Type:** `package`

**Default:**

```nix
pkgs.reframe
```

**Declared in:** [nixos/modules/services/networking/reframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/reframe.nix)

## `services.reframe.configs`

Configurations for ReFrame

**Type:** `attribute set of (open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    main = {
      reframe = {
        card = "card0";
        connector = "eDP-1";
        rotation = 0;
        desktop-width = 1920;
        desktop-height = 1080;
        monitor-x = 0;
        monitor-y = 0;
        default-width = 1920;
        default-height = 1080;
        resize = true;
        cursor = true;
        wakeup = true;
        damage = "cpu";
        fps = 30;
      };
      vnc = {
        ip = "0.0.0.0";
        port = 5933;
        password = "password";
        type = "libvncserver";
      };
    };
  }
''
```

**Declared in:** [nixos/modules/services/networking/reframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/reframe.nix)
