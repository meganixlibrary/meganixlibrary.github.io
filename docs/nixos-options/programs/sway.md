---
title: "programs.sway"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.sway"
license: "MIT"
options: 8
---

# programs.sway

## `programs.sway.enable`

Whether to enable Sway, the i3-compatible tiling Wayland compositor. You can manually launch Sway by executing "exec sway" on a TTY. Copy /etc/sway/config to ~/.config/sway/config to modify the default configuration. See <https://github.com/swaywm/sway/wiki> and "man 5 sway" for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.package`

The sway package to use. If the package is not overridable with `extraSessionCommands`, `extraOptions`, `withBaseWrapper`, `withGtkWrapper`, `enableXWayland` and `isNixOS`, then the module options `wrapperFeatures`, `extraSessionCommands`, `extraOptions` and `xwayland` will have no effect.

Set to `null` to not add any Sway package to your path. This should be done if you want to use the Home Manager Sway module to install Sway.

**Type:** `null or package`

**Default:**

```nix
pkgs.sway
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.extraOptions`

Command line arguments passed to launch Sway. Please DO NOT report issues if you use an unsupported GPU (proprietary drivers).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
  "--debug"
  "--unsupported-gpu"
]
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.extraPackages`

Extra packages to be installed system wide. See <https://github.com/swaywm/sway/wiki/Useful-add-ons-for-sway> and <https://github.com/swaywm/sway/wiki/i3-Migration-Guide#common-x11-apps-used-on-i3-with-wayland-alternatives> for a list of useful software.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ brightnessctl foot grim pulseaudio swayidle swaylock wmenu ];
```

**Example:**

```nix
with pkgs; [ i3status i3status-rust alacritty rofi light ]
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.extraSessionCommands`

Shell commands executed just before Sway is started. See <https://github.com/swaywm/sway/wiki/Running-programs-natively-under-wayland> and <https://github.com/swaywm/wlroots/blob/master/docs/env_vars.md> for some useful environment variables.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # SDL:
  export SDL_VIDEODRIVER=wayland
  # QT (needs qt5.qtwayland in systemPackages):
  export QT_QPA_PLATFORM=wayland-egl
  export QT_WAYLAND_DISABLE_WINDOWDECORATION="1"
  # Fix for some Java AWT applications (e.g. Android Studio),
  # use this if they aren't displayed properly:
  export _JAVA_AWT_WM_NONREPARENTING=1
''
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.wrapperFeatures.base`

Whether to enable the base wrapper to execute extra session commands and prepend a dbus-run-session to the sway command.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.wrapperFeatures.gtk`

Whether to enable the wrapGAppsHook wrapper to execute sway with required environment variables for GTK applications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)

## `programs.sway.xwayland.enable`

Whether to enable XWayland.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/sway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/sway.nix)
