---
title: "services.xserver.windowManager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xserver.windowManager"
license: "MIT"
options: 83
part_of: "services/xserver.md"
---

# services.xserver.windowManager

## `services.xserver.windowManager."2bwm".enable`

Whether to enable 2bwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/2bwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/2bwm.nix)

## `services.xserver.windowManager.awesome.enable`

Whether to enable Awesome window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/awesome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/awesome.nix)

## `services.xserver.windowManager.awesome.package`

The awesome package to use.

**Type:** `package`

**Default:**

```nix
pkgs.awesome
```

**Declared in:** [nixos/modules/services/x11/window-managers/awesome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/awesome.nix)

## `services.xserver.windowManager.awesome.luaModules`

List of lua packages available for being used in the Awesome configuration.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.luaPackages.vicious ]
```

**Declared in:** [nixos/modules/services/x11/window-managers/awesome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/awesome.nix)

## `services.xserver.windowManager.awesome.noArgb`

Disable client transparency support, which can be greatly detrimental to performance in some setups

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/window-managers/awesome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/awesome.nix)

## `services.xserver.windowManager.berry.enable`

Whether to enable berry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/berry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/berry.nix)

## `services.xserver.windowManager.bspwm.enable`

Whether to enable bspwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/bspwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/bspwm.nix)

## `services.xserver.windowManager.bspwm.package`

The bspwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bspwm
```

**Declared in:** [nixos/modules/services/x11/window-managers/bspwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/bspwm.nix)

## `services.xserver.windowManager.bspwm.configFile`

Path to the bspwm configuration file. If null, \$HOME/.config/bspwm/bspwmrc will be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.bspwm}/share/doc/bspwm/examples/bspwmrc"
```

**Declared in:** [nixos/modules/services/x11/window-managers/bspwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/bspwm.nix)

## `services.xserver.windowManager.bspwm.sxhkd.package`

The sxhkd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sxhkd
```

**Declared in:** [nixos/modules/services/x11/window-managers/bspwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/bspwm.nix)

## `services.xserver.windowManager.bspwm.sxhkd.configFile`

Path to the sxhkd configuration file. If null, \$HOME/.config/sxhkd/sxhkdrc will be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.bspwm}/share/doc/bspwm/examples/sxhkdrc"
```

**Declared in:** [nixos/modules/services/x11/window-managers/bspwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/bspwm.nix)

## `services.xserver.windowManager.clfswm.enable`

Whether to enable clfswm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/clfswm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/clfswm.nix)

## `services.xserver.windowManager.clfswm.package`

The clfswm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sbclPackages.clfswm
```

**Declared in:** [nixos/modules/services/x11/window-managers/clfswm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/clfswm.nix)

## `services.xserver.windowManager.cwm.enable`

Whether to enable cwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/cwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/cwm.nix)

## `services.xserver.windowManager.dk.enable`

Whether to enable dk.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/dk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/dk.nix)

## `services.xserver.windowManager.dk.package`

The dk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dk
```

**Declared in:** [nixos/modules/services/x11/window-managers/dk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/dk.nix)

## `services.xserver.windowManager.dwm.enable`

Whether to enable dwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/dwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/dwm.nix)

## `services.xserver.windowManager.dwm.package`

The dwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dwm
```

**Example:**

```nix
pkgs.dwm.overrideAttrs (oldAttrs: rec {
  patches = [
    (super.fetchpatch {
      url = "https://dwm.suckless.org/patches/steam/dwm-steam-6.2.diff";
      sha256 = "sha256-f3lffBjz7+0Khyn9c9orzReoLTqBb/9gVGshYARGdVc=";
    })
  ];
})
```

**Declared in:** [nixos/modules/services/x11/window-managers/dwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/dwm.nix)

## `services.xserver.windowManager.dwm.extraSessionCommands`

Shell commands executed just before dwm is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/window-managers/dwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/dwm.nix)

## `services.xserver.windowManager.e16.enable`

Whether to enable e16.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/e16.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/e16.nix)

## `services.xserver.windowManager.evilwm.enable`

Whether to enable evilwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/evilwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/evilwm.nix)

## `services.xserver.windowManager.exwm.enable`

Whether to enable exwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/exwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/exwm.nix)

## `services.xserver.windowManager.exwm.package`

The Emacs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.emacs
```

**Example:**

```nix
pkgs.emacs-gtk
```

**Declared in:** [nixos/modules/services/x11/window-managers/exwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/exwm.nix)

## `services.xserver.windowManager.exwm.extraPackages`

Extra packages available to Emacs. The value must be a function which receives the attrset defined in `emacs.pkgs` as the sole argument.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
epkgs: []
```

**Example:**

```nix
epkgs: [
  epkgs.emms
  epkgs.magit
  epkgs.proof-general
]
```

**Declared in:** [nixos/modules/services/x11/window-managers/exwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/exwm.nix)

## `services.xserver.windowManager.exwm.loadScript`

Emacs lisp code to be run after loading the user's init file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"(require 'exwm)"
```

**Example:**

```nix
''
  (require 'exwm)
  (exwm-enable)
''
```

**Declared in:** [nixos/modules/services/x11/window-managers/exwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/exwm.nix)

## `services.xserver.windowManager.fluxbox.enable`

Whether to enable fluxbox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/fluxbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/fluxbox.nix)

## `services.xserver.windowManager.fvwm2.enable`

Whether to enable Fvwm2 window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/fvwm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/fvwm2.nix)

## `services.xserver.windowManager.fvwm2.gestures`

Whether or not to enable libstroke for gesture support

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/window-managers/fvwm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/fvwm2.nix)

## `services.xserver.windowManager.fvwm3.enable`

Whether to enable Fvwm3 window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/fvwm3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/fvwm3.nix)

## `services.xserver.windowManager.hackedbox.enable`

Whether to enable hackedbox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/hackedbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/hackedbox.nix)

## `services.xserver.windowManager.herbstluftwm.enable`

Whether to enable herbstluftwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/herbstluftwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/herbstluftwm.nix)

## `services.xserver.windowManager.herbstluftwm.package`

The herbstluftwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.herbstluftwm
```

**Declared in:** [nixos/modules/services/x11/window-managers/herbstluftwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/herbstluftwm.nix)

## `services.xserver.windowManager.herbstluftwm.configFile`

Path to the herbstluftwm configuration file. If left at the default value, \$XDG_CONFIG_HOME/herbstluftwm/autostart will be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/window-managers/herbstluftwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/herbstluftwm.nix)

## `services.xserver.windowManager.hypr.enable`

Whether to enable hypr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/hypr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/hypr.nix)

## `services.xserver.windowManager.i3.enable`

Whether to enable i3 window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/i3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/i3.nix)

## `services.xserver.windowManager.i3.package`

The i3 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.i3
```

**Declared in:** [nixos/modules/services/x11/window-managers/i3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/i3.nix)

## `services.xserver.windowManager.i3.configFile`

Path to the i3 configuration file. If left at the default value, \$HOME/.i3/config will be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/window-managers/i3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/i3.nix)

## `services.xserver.windowManager.i3.extraPackages`

Extra packages to be installed system wide.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  dmenu
  i3status
]
```

**Declared in:** [nixos/modules/services/x11/window-managers/i3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/i3.nix)

## `services.xserver.windowManager.i3.extraSessionCommands`

Shell commands executed just before i3 is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/window-managers/i3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/i3.nix)

## `services.xserver.windowManager.i3.updateSessionEnvironment`

Whether to run dbus-update-activation-environment and systemctl import-environment before session start. Required for xdg portals to function properly.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/i3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/i3.nix)

## `services.xserver.windowManager.icewm.enable`

Whether to enable icewm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/icewm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/icewm.nix)

## `services.xserver.windowManager.jwm.enable`

Whether to enable jwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/jwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/jwm.nix)

## `services.xserver.windowManager.katriawm.enable`

Whether to enable katriawm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/katriawm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/katriawm.nix)

## `services.xserver.windowManager.katriawm.package`

The katriawm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.katriawm
```

**Declared in:** [nixos/modules/services/x11/window-managers/katriawm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/katriawm.nix)

## `services.xserver.windowManager.leftwm.enable`

Whether to enable leftwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/leftwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/leftwm.nix)

## `services.xserver.windowManager.lwm.enable`

Whether to enable lwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/lwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/lwm.nix)

## `services.xserver.windowManager.metacity.enable`

Whether to enable metacity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/metacity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/metacity.nix)

## `services.xserver.windowManager.mlvwm.enable`

Whether to enable Macintosh-like Virtual Window Manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/mlvwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/mlvwm.nix)

## `services.xserver.windowManager.mlvwm.configFile`

Path to the mlvwm configuration file. If left at the default value, \$HOME/.mlvwmrc will be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/window-managers/mlvwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/mlvwm.nix)

## `services.xserver.windowManager.mwm.enable`

Whether to enable mwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/mwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/mwm.nix)

## `services.xserver.windowManager.nimdow.enable`

Whether to enable nimdow.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/nimdow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/nimdow.nix)

## `services.xserver.windowManager.nimdow.package`

The nimdow package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nimdow
```

**Declared in:** [nixos/modules/services/x11/window-managers/nimdow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/nimdow.nix)

## `services.xserver.windowManager.notion.enable`

Whether to enable notion.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/notion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/notion.nix)

## `services.xserver.windowManager.openbox.enable`

Whether to enable openbox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/openbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/openbox.nix)

## `services.xserver.windowManager.oxwm.enable`

Whether to enable oxwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/oxwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/oxwm.nix)

## `services.xserver.windowManager.oxwm.package`

The oxwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.oxwm
```

**Declared in:** [nixos/modules/services/x11/window-managers/oxwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/oxwm.nix)

## `services.xserver.windowManager.pekwm.enable`

Whether to enable pekwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/pekwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/pekwm.nix)

## `services.xserver.windowManager.qtile.enable`

Whether to enable qtile.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/qtile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/qtile.nix)

## `services.xserver.windowManager.qtile.package`

The qtile package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3.pkgs.qtile
```

**Declared in:** [nixos/modules/services/x11/window-managers/qtile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/qtile.nix)

## `services.xserver.windowManager.qtile.configFile`

Path to the qtile configuration file. If null, \$XDG_CONFIG_HOME/qtile/config.py will be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./your_config.py
```

**Declared in:** [nixos/modules/services/x11/window-managers/qtile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/qtile.nix)

## `services.xserver.windowManager.qtile.extraPackages`

Extra Python packages available to Qtile. An example would be to include `python3Packages.qtile-extras` for additional unofficial widgets.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
python3Packages: with python3Packages; [];
```

**Example:**

```nix
python3Packages: with python3Packages; [
  qtile-extras
];
```

**Declared in:** [nixos/modules/services/x11/window-managers/qtile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/qtile.nix)

## `services.xserver.windowManager.ratpoison.enable`

Whether to enable ratpoison.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/ratpoison.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/ratpoison.nix)

## `services.xserver.windowManager.smallwm.enable`

Whether to enable smallwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/smallwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/smallwm.nix)

## `services.xserver.windowManager.spectrwm.enable`

Whether to enable spectrwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/spectrwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/spectrwm.nix)

## `services.xserver.windowManager.stumpwm.enable`

Whether to enable stumpwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/stumpwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/stumpwm.nix)

## `services.xserver.windowManager.stumpwm.package`

The stumpwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stumpwm
```

**Declared in:** [nixos/modules/services/x11/window-managers/stumpwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/stumpwm.nix)

## `services.xserver.windowManager.tinywm.enable`

Whether to enable tinywm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/tinywm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/tinywm.nix)

## `services.xserver.windowManager.twm.enable`

Whether to enable twm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/twm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/twm.nix)

## `services.xserver.windowManager.vxwm.enable`

Whether to enable vxwm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/vxwm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/vxwm.nix)

## `services.xserver.windowManager.windowlab.enable`

Whether to enable windowlab.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/windowlab.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/windowlab.nix)

## `services.xserver.windowManager.windowmaker.enable`

Whether to enable windowmaker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/windowmaker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/windowmaker.nix)

## `services.xserver.windowManager.wmderland.enable`

Whether to enable wmderland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/wmderland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/wmderland.nix)

## `services.xserver.windowManager.wmderland.extraPackages`

Extra packages to be installed system wide.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  rofi
  dunst
  light
  hsetroot
  feh
  rxvt-unicode
]
```

**Declared in:** [nixos/modules/services/x11/window-managers/wmderland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/wmderland.nix)

## `services.xserver.windowManager.wmderland.extraSessionCommands`

Shell commands executed just before wmderland is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/window-managers/wmderland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/wmderland.nix)

## `services.xserver.windowManager.wmii.enable`

Whether to enable wmii.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/wmii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/wmii.nix)

## `services.xserver.windowManager.xmonad.enable`

Whether to enable xmonad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.enableConfiguredRecompile`

Enable recompilation even if `config` is set to a non-null value. This adds the necessary Haskell dependencies (GHC with packages) to the xmonad binary's environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.enableContribAndExtras`

Enable xmonad-{contrib,extras} in Xmonad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.config`

Configuration from which XMonad gets compiled. If no value is specified, a vanilla xmonad binary is put in PATH, which will attempt to recompile and exec your xmonad config from \$HOME/.xmonad. This setup is then analogous to other (non-NixOS) linux distributions.

If you do set this option, you likely want to use "launch" as your entry point for xmonad (as in the example), to avoid xmonad's recompilation logic on startup. Doing so will render the default "mod+q" restart key binding dysfunctional though, because that attempts to call your binary with the "--restart" command line option, unless you implement that yourself. You way mant to bind "mod+q" to `(restart "xmonad" True)` instead, which will just restart xmonad from PATH. This allows e.g. switching to the new xmonad binary after rebuilding your system with nixos-rebuild. For the same reason, ghc is not added to the environment when this option is set, unless `enableConfiguredRecompile` is set to `true`.

If you actually want to run xmonad with a config specified here, but also be able to recompile and restart it from a copy of that source in \$HOME/.xmonad on the fly, set `enableConfiguredRecompile` to `true` and implement something like "compileRestart" from the example. This should allow you to switch at will between the local xmonad and the one NixOS puts in your PATH.

**Type:** `null or absolute path or string`

**Default:**

```nix
null
```

**Example:**

```nix
''
  import XMonad
  import XMonad.Util.EZConfig (additionalKeys)
  import Control.Monad (when)
  import Text.Printf (printf)
  import System.Posix.Process (executeFile)
  import System.Info (arch,os)
  import System.Environment (getArgs)
  import System.FilePath ((</>))
  
  compiledConfig = printf "xmonad-%s-%s" arch os
  
  myConfig = defaultConfig
    { modMask = mod4Mask -- Use Super instead of Alt
    , terminal = "urxvt" }
    `additionalKeys`
    [ ( (mod4Mask,xK_r), compileRestart True)
    , ( (mod4Mask,xK_q), restart "xmonad" True ) ]
  
  compileRestart resume = do
    dirs  <- asks directories
    whenX (recompile dirs True) $ do
      when resume writeStateToFile
      catchIO
          ( do
              args <- getArgs
              executeFile (cacheDir dirs </> compiledConfig) False args Nothing
          )
  
  main = getDirectories >>= launch myConfig
  
  --------------------------------------------
  {- For versions before 0.17.0 use this instead -}
  --------------------------------------------
  -- compileRestart resume =
  --   whenX (recompile True) $
  --     when resume writeStateToFile
  --       *> catchIO
  --         ( do
  --             dir <- getXMonadDataDir
  --             args <- getArgs
  --             executeFile (dir </> compiledConfig) False args Nothing
  --         )
  --
  -- main = launch myConfig
  --------------------------------------------
  
''
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.extraPackages`

Extra packages available to ghc when rebuilding Xmonad. The value must be a function which receives the attrset defined in `haskellPackages` as the sole argument.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
self: []
```

**Example:**

```nix
haskellPackages: [
  haskellPackages.xmonad-contrib
  haskellPackages.monad-logger
]
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.ghcArgs`

Command line arguments passed to the compiler (ghc) invocation when xmonad.config is set.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.haskellPackages`

haskellPackages used to build Xmonad and other packages. This can be used to change the GHC version used to build Xmonad and the packages listed in `extraPackages`.

**Type:** `attribute set`

**Default:**

```nix
pkgs.haskellPackages
```

**Example:**

```nix
pkgs.haskell.packages.ghc910
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)

## `services.xserver.windowManager.xmonad.xmonadCliArgs`

Command line arguments passed to the xmonad binary.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/x11/window-managers/xmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/window-managers/xmonad.nix)
