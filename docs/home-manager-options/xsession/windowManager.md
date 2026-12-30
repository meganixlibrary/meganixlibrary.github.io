---
title: "xsession.windowManager"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/xsession.html#opt-xsession.windowManager.awesome.enable"
license: "MIT"
options: 68
---

# xsession.windowManager

**Parts of this page:**

- [xsession.windowManager.i3](windowManager/i3.md): 88 options

## `xsession.windowManager.awesome.enable`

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

**Declared in:** [home-manager/modules/services/window-managers/awesome.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/awesome.nix)

## `xsession.windowManager.awesome.package`

The awesome package to use. to use for running the Awesome WM

**Type:** `package`

**Default:**

```nix
pkgs.awesome
```

**Declared in:** [home-manager/modules/services/window-managers/awesome.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/awesome.nix)

## `xsession.windowManager.awesome.luaModules`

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

**Declared in:** [home-manager/modules/services/window-managers/awesome.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/awesome.nix)

## `xsession.windowManager.awesome.noArgb`

Disable client transparency support, which can be greatly detrimental to performance in some setups

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/awesome.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/awesome.nix)

## `xsession.windowManager.bspwm.enable`

Whether to enable bspwm window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.package`

The bspwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bspwm
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.alwaysResetDesktops`

If set to `true`, desktops configured in `monitors` will be reset every time the config is run.

If set to `false`, desktops will only be configured the first time the config is run. This is useful if you want to dynamically add desktops and you don't want them to be destroyed if you re-run `bspwmrc`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.extraConfig`

Additional shell commands to be run at the end of the config file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  bspc subscribe all > ~/bspc-report.log &
''
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.extraConfigEarly`

Like extraConfig, except commands are run at the start of the config file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.monitors`

Specifies the names of desktops to create on each monitor.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HDMI-0 = [
    "web"
    "terminal"
    "III"
    "IV"
  ];
}
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules`

Rule configuration. The keys of the attribute set are the targets of the rules.

**Type:** `attribute set of (open submodule of attribute set of (boolean or signed integer or floating point number or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Gimp = {
    desktop = "^8";
    follow = true;
    state = "floating";
  };
  "Kupfer.py" = {
    focus = true;
  };
  Screenkey = {
    manage = false;
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.border`

Whether the node should have border.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.center`

Whether the node will be put in the center, in floating mode.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.desktop`

The desktop where the rule should be applied.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"^8"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.focus`

Whether the node should gain focus on creation.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.follow`

Whether focus should follow the node when it is moved.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.hidden`

Whether the node should occupy any space.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.layer`

The layer where a new window should spawn.

**Type:** `null or one of "below", "normal", "above"`

**Default:**

```nix
null
```

**Example:**

```nix
"above"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.locked`

Whether the node should ignore `node --close` messages.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.manage`

Whether the window should be managed by bspwm. If false, the window will be ignored by bspwm entirely. This is useful for overlay apps, e.g. screenshot tools.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.marked`

Whether the node will be marked for deferred actions.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.monitor`

The monitor where the rule should be applied.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"HDMI-0"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.node`

The node where the rule should be applied.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.private`

Whether the node should stay in the same tiling position and size.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.rectangle`

The node's geometry, in the format `WxH+X+Y`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"800x600+32+32"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.splitDir`

The direction where the container is going to be split.

**Type:** `null or one of "north", "west", "south", "east"`

**Default:**

```nix
null
```

**Example:**

```nix
"south"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.splitRatio`

The ratio between the new window and the previous existing window in the desktop.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
0.65
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.state`

The state in which a new window should spawn.

**Type:** `null or one of "tiled", "pseudo_tiled", "floating", "fullscreen"`

**Default:**

```nix
null
```

**Example:**

```nix
"floating"
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.rules.<name>.sticky`

Whether the node should stay on the focused desktop.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.settings`

General settings given to `bspc config`.

**Type:** `attribute set of (boolean or signed integer or floating point number or string or list of (boolean or signed integer or floating point number or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  border_width = 2;
  gapless_monocle = true;
  split_ratio = 0.52;
}
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.bspwm.startupPrograms`

Programs to be executed during startup.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "numlockx on"
  "tilda"
]
```

**Declared in:** [home-manager/modules/services/window-managers/bspwm](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/bspwm)

## `xsession.windowManager.command`

Command to use to start the window manager.

The default value allows integration with NixOS' generated xserver configuration.

Extra actions and commands can be specified in [`xsession.initExtra`](../xsession.md#xsessioninitextra).

**Type:** `string`

**Default:**

```nix
"test -n \"$1\" && eval \"$@\""
```

**Example:**

```nix
let
  xmonad = pkgs.xmonad-with-packages.override {
    packages = self: [ self.xmonad-contrib self.taffybar ];
  };
in
  "${xmonad}/bin/xmonad";
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

## `xsession.windowManager.exwm.enable`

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

**Declared in:** [home-manager/modules/services/window-managers/exwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/exwm.nix)

## `xsession.windowManager.exwm.package`

The emacs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.emacs
```

**Example:**

```nix
pkgs.emacs-gtk
```

**Declared in:** [home-manager/modules/services/window-managers/exwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/exwm.nix)

## `xsession.windowManager.exwm.extraPackages`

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

**Declared in:** [home-manager/modules/services/window-managers/exwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/exwm.nix)

## `xsession.windowManager.exwm.loadScript`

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

**Declared in:** [home-manager/modules/services/window-managers/exwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/exwm.nix)

## `xsession.windowManager.fluxbox.enable`

Whether to enable Fluxbox window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.package`

The fluxbox package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fluxbox
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.apps`

Apps configuration for Fluxbox, written to `~/.fluxbox/apps`. Look at the `fluxbox(1)` manpage for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.extraCommandLineArgs`

Extra command line arguments to pass to `fluxbox`. Look at the `fluxbox(1)` manpage for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-log"
  "/tmp/fluxbox.log"
]
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.init`

Init configuration for Fluxbox, written to `~/.fluxbox/init`. Look at the `fluxbox(1)` manpage for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.keys`

Keyboard shortcuts configuration for Fluxbox, written to `~/.fluxbox/keys`. Look at the `fluxbox-keys(1)` manpage for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.menu`

Menu configuration for Fluxbox, written to `~/.fluxbox/menu`. Look at the `fluxbox-menu(1)` manpage for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.slitlist`

Slitlist configuration for Fluxbox, written to `~/.fluxbox/slitlist`. Look at the `fluxbox(1)` manpage for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.fluxbox.windowmenu`

Window menu configuration for Fluxbox, written to `~/.fluxbox/windowmenu`. Look at the `fluxbox-menu(1)` manpage for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/fluxbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/fluxbox.nix)

## `xsession.windowManager.herbstluftwm.enable`

Whether to enable herbstluftwm window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.enableAlias`

Set an alias for the `herbstclient` command in the `autostart` script that only stores its arguments and executes them all at once at the end of the `autostart` script.

This reduces the amount of flickering you get while all options are being applied and improves the performance.

On the other hand, this makes it more difficult to write bash functions that call `herbstclient`. You can work around this by calling `command herbstclient` in your functions to still get some of the benefits of enabling this alias.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.package`

The herbstluftwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.herbstluftwm
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.extraConfig`

Extra configuration lines to add verbatim to `$XDG_CONFIG_HOME/herbstluftwm/autostart`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  herbstclient set_layout max
  herbstclient detect_monitors
''
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.keybinds`

Herbstluftwm keybinds.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Mod4-o = "split right";
  Mod4-u = "split bottom";
}
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.mousebinds`

Herbstluftwm mousebinds.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Mod4-B1 = "move";
  Mod4-B3 = "resize";
}
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.rules`

Herbstluftwm rules.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "windowtype~'_NET_WM_WINDOW_TYPE_(DIALOG|UTILITY|SPLASH)' focus=on pseudotile=on"
  "windowtype~'_NET_WM_WINDOW_TYPE_(NOTIFICATION|DOCK|DESKTOP)' manage=off"
]
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.settings`

Herbstluftwm settings.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gapless_grid = false;
  window_border_width = 1;
  window_border_active_color = "#FF0000";
}
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.herbstluftwm.tags`

Tags to create on startup.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "work"
  "browser"
  "music"
  "gaming"
]
```

**Declared in:** [home-manager/modules/services/window-managers/herbstluftwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/herbstluftwm.nix)

## `xsession.windowManager.spectrwm.enable`

Whether to enable Spectrwm window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.spectrwm.package`

The spectrwm package to use. providing the spectrwm command

**Type:** `package`

**Default:**

```nix
pkgs.spectrwm
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.spectrwm.bindings`

Spectrwm keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  quit = "Mod+Shift+q";
  restart = "Mod+Shift+r";
  term = "Mod+Return";
}
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.spectrwm.programs`

Spectrwm programs variables.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  term = "alacritty";
  search = "dmenu -ip -p 'Window name/id:';
}
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.spectrwm.quirks`

Spectrwm quicks (custom window rules).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Matplotlib = "FLOAT";
  Pavucontrol = "FLOAT";
}
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.spectrwm.settings`

Spectrwm settings.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  focus_close = "next";
  focus_mode = "manual";
  modkey = "Mod4";
  workspace_limit = 5;
}
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.spectrwm.unbindings`

List of keybindings to disable from default Spectrwm configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "MOD+e"
  "MOD+f"
  "MOD+m"
  "MOD+s"
  "MOD+u"
  "MOD+t"
]
```

**Declared in:** [home-manager/modules/services/window-managers/spectrwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/spectrwm.nix)

## `xsession.windowManager.xmonad.enable`

Whether to enable xmonad window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)

## `xsession.windowManager.xmonad.enableContribAndExtras`

Enable xmonad-{contrib,extras} in xmonad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)

## `xsession.windowManager.xmonad.buildScript`

Build script for your xmonad configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeText "build" ''
  #!/bin/sh

  # Enable -threaded
  ghc --make xmonad.hs -threaded -i -ilib -fforce-recomp -main-is main -v0 -O2 -o "$1"
''
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)

## `xsession.windowManager.xmonad.config`

The configuration file to be used for xmonad. This must be an absolute path or `null` in which case `~/.xmonad/xmonad.hs` will not be managed by Home Manager.

If this option is set to a non-`null` value, recompilation of xmonad outside of Home Manager (e.g. via `xmonad --recompile`) will fail.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeText "xmonad.hs" ''
  import XMonad
  main = xmonad defaultConfig
      { terminal    = "urxvt"
      , modMask     = mod4Mask
      , borderWidth = 3
      }
''
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)

## `xsession.windowManager.xmonad.extraPackages`

Extra packages available to GHC when rebuilding xmonad. The value must be a function which receives the attribute set defined in `haskellPackages` as the sole argument.

**Type:** `unspecified value`

**Default:**

```nix
"self: []"
```

**Example:**

```nix
haskellPackages: [
  haskellPackages.xmonad-contrib
  haskellPackages.monad-logger
]
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)

## `xsession.windowManager.xmonad.haskellPackages`

The `haskellPackages` used to build xmonad and other packages. This can be used to change the GHC version used to build xmonad and the packages listed in `extraPackages`.

**Type:** `unspecified value`

**Default:**

```nix
pkgs.haskellPackages
```

**Example:**

```nix
pkgs.haskell.packages.ghc912
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)

## `xsession.windowManager.xmonad.libFiles`

Additional files that will be saved in `~/.xmonad/lib/` and included in the configuration build. The keys are the file names while the values are paths to the contents of the files.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "Tools.hs" = pkgs.writeText "Tools.hs" ''
     module Tools where
     screenshot = "scrot"
   '';
}
```

**Declared in:** [home-manager/modules/services/window-managers/xmonad.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/xmonad.nix)
