---
title: "wayland.windowManager"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/wayland.html#opt-wayland.windowManager.hyprland.enable"
license: "MIT"
options: 73
---

# wayland.windowManager

**Parts of this page:**

- [wayland.windowManager.sway](windowManager/sway.md): 114 options

## `wayland.windowManager.hyprland.enable`

Whether to enable configuration for Hyprland, a tiling Wayland compositor that doesn't sacrifice on its looks.

> **Note:** This module configures Hyprland and adds it to your user's `PATH`, but does not make certain system-level changes. NixOS users should enable the NixOS module with `programs.hyprland.enable`, which makes system-level changes such as adding a desktop session entry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.package`

The hyprland package to use. Set this to null if you use the NixOS module to install Hyprland.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprland
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.configType`

The type of Hyprland configuration to generate.

`hyprlang` writes `$XDG_CONFIG_HOME/hypr/hyprland.conf`. `lua` writes `$XDG_CONFIG_HOME/hypr/hyprland.lua`.

**Type:** `one of "hyprlang", "lua"`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "26.05" then "lua" else "hyprlang"
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.extraConfig`

Extra configuration content appended to the generated Hyprland file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  hl.on("window.open", function()
    hl.timer(function()
      hl.dispatch(hl.dsp.exec_cmd("notify-send 'Window opened'"))
    end, {
      timeout = 100,
      type = "oneshot",
    })
  end)
''
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.extraLuaFiles`

Extra Lua files written under `$XDG_CONFIG_HOME/hypr`.

Attribute names are used as Lua module names and converted to file names with a `.lua` suffix added when missing. For example, `bindings` writes `$XDG_CONFIG_HOME/hypr/bindings.lua`, while `lib.helpers` writes `$XDG_CONFIG_HOME/hypr/lib/helpers.lua`.

Files with `autoLoad` enabled generate `require(...)` calls in `$XDG_CONFIG_HOME/hypr/hyprland.lua` after adding the Hypr config directory to Lua's `package.path`. Use `autoLoad = false` for helper modules that are imported by other Lua files.

This option only affects generated files when [`wayland.windowManager.hyprland.configType`](#waylandwindowmanagerhyprlandconfigtype) is `"lua"`.

**Type:** `attribute set of ((submodule) or (absolute path or strings concatenated with "\n") convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "00-vars" = '\'
    local M = {}
    M.mainMod = "SUPER"
    return M
  '\';

  "ui.bindings" = {
    content = ./bindings.lua;
    autoLoad = true;
  };

  "lib.helpers" = {
    content = ./helpers.lua;
    autoLoad = false;
  };

  "from-path.lua" = ./startup.lua;
}
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.extraLuaFiles.<name>.autoLoad`

Whether to generate a `require(...)` call for this file in `$XDG_CONFIG_HOME/hypr/hyprland.lua`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.extraLuaFiles.<name>.content`

Lua file content, set either by specifying a path to a Lua file or by providing a multi-line Lua string.

**Type:** `absolute path or strings concatenated with "\n"`

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.finalPackage`

The Hyprland package after applying configuration.

**Type:** `null or package` (read only)

**Default:**

`wayland.windowManager.hyprland.package` with applied configuration

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.finalPortalPackage`

The xdg-desktop-portal-hyprland package after overriding its hyprland input.

**Type:** `null or package` (read only)

**Default:**

`wayland.windowManager.hyprland.portalPackage` with\
`wayland.windowManager.hyprland.finalPackage` override

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.importantPrefixes`

List of prefix of attributes to source at the top of the config.

**Type:** `list of string`

**Default:**

```nix
[
  "$"
  "bezier"
  "curve"
  "name"
  "output"
]
```

**Example:**

```nix
[
  "$"
  "bezier"
]
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.plugins`

List of Hyprland plugins to use. Can either be packages or absolute plugin paths.

**Type:** `list of (package or absolute path)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.portalPackage`

The xdg-desktop-portal-hyprland package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.xdg-desktop-portal-hyprland
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.settings`

Hyprland configuration written in Nix. Entries with the same key should be written as lists. Variables' and colors' names should be quoted. See <https://wiki.hypr.land> for more examples.

> **Note:** Use the [`wayland.windowManager.hyprland.plugins`](#waylandwindowmanagerhyprlandplugins) option to declare plugins.

When [`wayland.windowManager.hyprland.configType`](#waylandwindowmanagerhyprlandconfigtype) is `"lua"`, each attribute maps to an `hl.<name>(...)` call. List values generate one call per element.

Attribute values with an `_args` list generate multi-argument calls. Attribute values with `_var` generate a Lua local variable instead of an `hl.<name>(...)` call. If no `name` is set, the attribute name is used as the Lua variable name. Values created with `lib.generators.mkLuaInline` are rendered as raw Lua expressions.

**Type:** `Hyprland configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mod = {
    _var = "SUPER";
  };

  config = {
    general = {
      gaps_in = 5;
      gaps_out = 20;
      border_size = 2;
    };

    decoration = {
      rounding = 10;
    };
  };

  bind = [
    {
      _args = [
        (lib.generators.mkLuaInline "mod .. \" + Q\"")
        (lib.generators.mkLuaInline "hl.dsp.window.close()")
        { locked = true; }
      ];
    }
    {
      _args = [
        "SUPER + RETURN"
        (lib.generators.mkLuaInline "hl.dsp.exec_cmd(\"kitty\")")
      ];
    }
    {
      _args = [
        "ALT + R"
        (lib.generators.mkLuaInline "hl.dsp.submap(\"resize\")")
      ];
    }
  ];

  define_submap = {
    _args = [
      "resize"
      (lib.generators.mkLuaInline "function()\n  hl.bind(\"right\", hl.dsp.window.resize({ x = 10, y = 0, relative = true }), { repeating = true })\n  hl.bind(\"left\", hl.dsp.window.resize({ x = -10, y = 0, relative = true }), { repeating = true })\n  hl.bind(\"escape\", hl.dsp.submap(\"reset\"))\nend")
    ];
  };

  window_rule = {
    match.class = "kitty";
    border_size = 2;
  };

  on = {
    _args = [
      "hyprland.start"
      (lib.generators.mkLuaInline "function()\n  hl.exec_cmd(\"waybar\")\nend")
    ];
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.sourceFirst`

Whether to enable putting source entries at the top of the configuration .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.submaps`

Attribute set of Hyprland submaps.

See <https://wiki.hypr.land/Configuring/Basics/Binds/#submaps> to learn about submaps.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # submap to change window focus with vim keys
  move_focus = {
    settings = {
      bind = [
        ", h, movefocus, l"
        ", j, movefocus, d"
        ", k, movefocus, u"
        ", l, movefocus, r"

        ", escape, submap, reset"
      ];
    };
  };

  other_submap = {
    settings = {
      # ...
    };
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.submaps.<name>.onDispatch`

Submap to use after a dispatch. Can either be a name or `reset` to disable submap after any dispatch.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"reset"
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.submaps.<name>.settings`

Hyprland binds to be put in the submap.

String entries render only when [`wayland.windowManager.hyprland.configType`](#waylandwindowmanagerhyprlandconfigtype) is `"hyprlang"`.

Attribute set entries render only when [`wayland.windowManager.hyprland.configType`](#waylandwindowmanagerhyprlandconfigtype) is `"lua"`. Attribute values with an `_args` list generate multi-argument calls. Values created with `lib.generators.mkLuaInline` are rendered as raw Lua expressions.

**Type:** `Hyprland binds`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  binde = [
   ", right, resizeactive, 10 0"
   ", left, resizeactive, -10 0"
   ", up, resizeactive, 0 -10"
   ", down, resizeactive, 0 10"
  ];

  bind = [
    ", escape, submap, reset"
    {
      _args = [
        "escape"
        (lib.generators.mkLuaInline "hl.dsp.submap(\"reset\")")
      ];
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.systemd.enable`

Whether to enable `hyprland-session.target` on hyprland startup. This links to `graphical-session.target`. Some important environment variables will be imported to systemd and D-Bus user environment before reaching the target, including

- `DISPLAY`
- `HYPRLAND_INSTANCE_SIGNATURE`
- `WAYLAND_DISPLAY`
- `XDG_CURRENT_DESKTOP`
- `XDG_SESSION_TYPE`

> **Note:** Disable this option when Hyprland is started through UWSM, for example with the NixOS option `programs.hyprland.withUWSM`. UWSM manages the session targets and the environment itself. The startup commands stop `hyprland-session.target`, which propagates the stop to `graphical-session.target` and ends the UWSM session right after Hyprland starts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.systemd.enableXdgAutostart`

Whether to enable autostart of applications using `systemd-xdg-autostart-generator(8)`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.systemd.extraCommands`

Extra commands to be run after D-Bus activation.

**Type:** `list of string`

**Default:**

```nix
[
  "systemctl --user stop hyprland-session.target"
  "systemctl --user start hyprland-session.target"
]
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.systemd.variables`

Environment variables to be imported in the systemd & D-Bus user environment.

**Type:** `list of string`

**Default:**

```nix
[
  "DISPLAY"
  "HYPRLAND_INSTANCE_SIGNATURE"
  "WAYLAND_DISPLAY"
  "XDG_CURRENT_DESKTOP"
  "XDG_SESSION_TYPE"
]
```

**Example:**

```nix
[
  "--all"
]
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings`

xdg-desktop-portal-hyprland configuration written to `$XDG_CONFIG_HOME/hypr/xdph.conf`.

These settings require a portal package compatible with XDPH's configuration format. They are generated even when [`wayland.windowManager.hyprland.portalPackage`](#waylandwindowmanagerhyprlandportalpackage) is `null`, so the portal package may be managed by NixOS.

**Type:** `open submodule of attribute set of (Hyprland configuration value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    toplevel_dynamic_bind = true;
  };
  screencopy = {
    allow_token_by_default = true;
    cursor_mode = 2;
    custom_picker_binary = "hyprland-share-picker";
    force_shm = false;
    max_fps = 60;
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.general`

General XDPH settings.

**Type:** `open submodule of attribute set of (Hyprland configuration value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.general.toplevel_dynamic_bind`

Whether to bind the foreign toplevel manager dynamically when a screencasting session is created.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.screencopy`

XDPH screencasting settings.

**Type:** `open submodule of attribute set of (Hyprland configuration value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.screencopy.allow_token_by_default`

Whether to enable restore tokens by default in the share picker.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.screencopy.cursor_mode`

Default cursor mode for clients that do not specify one. Zero uses the protocol default, one hides the cursor, and two embeds it in the stream.

**Type:** `null or one of 0, 1, 2`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.screencopy.custom_picker_binary`

Custom share picker command. The command must produce output compatible with `hyprland-share-picker`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.screencopy.force_shm`

Whether to always use shared memory instead of DMA-BUF for screencasting.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xdph.settings.screencopy.max_fps`

Maximum frames per second for screencasting. A value of zero disables the limit.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.hyprland.xwayland.enable`

Whether or not to enable XWayland.

Overrides the `enableXWayland` option of the Hyprland package.

In newer versions of Hyprland, you can use the `wayland.windowManager.hyprland.settings.xwayland` option to avoid recompiling Hyprland.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/hyprland](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/hyprland)

## `wayland.windowManager.labwc.enable`

Whether to enable Labwc, a wayland window-stacking compositor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.package`

The labwc package to use. Set to `null` to use Nixos labwc package.

**Type:** `null or package`

**Default:**

```nix
pkgs.labwc
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.autostart`

Command to autostart when labwc start.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wayvnc &"
  "waybar &"
  "swaybg -c '#113344' >/dev/null 2>&1 &"
]
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.environment`

Environment variable to add when labwc start.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "XDG_CURRENT_DESKTOP=labwc:wlroots"
  "XKB_DEFAULT_LAYOUT=us"
]
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.extraConfig`

Extra lines appended to `$XDG_CONFIG_HOME/labwc/rc.xml`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  <tablet mapToOutput="" rotate="0" mouseEmulation="no">
    <!-- Active area dimensions are in mm -->
    <area top="0.0" left="0.0" width="0.0" height="0.0" />
    <map button="Tip" to="Left" />
    <map button="Stylus" to="Right" />
    <map button="Stylus2" to="Middle" />
  </tablet>
''
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.menu`

Config to configure labwc menu

**Type:** `list of XML value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    label = "pipemenu";
    menuId = "menu";
    execute = "/home/user/nix/scripts/pipe.sh";
  }
  {
    menuId = "client-menu";
    label = "Client Menu";
    icon = "";
    items = [
      {
        label = "Maximize";
        icon = "";
        action = {
          name = "ToggleMaximize";
        };
      }
      {
        label = "Fullscreen";
        action = {
          name = "ToggleFullscreen";
        };
      }
      {
        label = "Alacritty";
        action = {
          name = "Execute";
          command = "alacritty";
        };
      }
      {
        label = "Move Left";
        action = {
          name = "SendToDesktop";
          to = "left";
        };
      }
      {
        separator = { };
      }
      {
        label = "Workspace";
        menuId = "workspace";
        icon = "";
        items = [
          {
            label = "Move Left";
            action = {
              name = "SendToDesktop";
              to = "left";
            };
          }
        ];
      }
      {
        separator = true;
      }
    ];
  }
];
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.rc`

Config to configure labwc options. Use "@attributes" for attributes. See <https://labwc.github.io/labwc-config.5.html> for configuration.

**Type:** `open submodule of XML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  theme = {
    name = "nord";
    cornerRadius = 8;
    font = {
      "@name" = "FiraCode";
      "@size" = "11";
    };
  };
  keyboard = {
    default = true;
    keybind = [
      # <keybind key="W-Return"><action name="Execute" command="foot"/></keybind>
      {
        "@key" = "W-Return";
        action = {
          "@name" = "Execute";
          "@command" = "foot";
        };
      }
      # <keybind key="W-Esc"><action name="Execute" command="loot"/></keybind>
      {
        "@key" = "W-Esc";
        action = {
          "@name" = "Execute";
          "@command" = "loot";
        };
      }
    ];
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.systemd.enable`

Whether to enable `labwc-session.target` on labwc startup. This links to `graphical-session.target`. Some important environment variables will be imported to systemd and D-Bus user environment before reaching the target, including

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `XDG_CURRENT_DESKTOP`

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.systemd.extraCommands`

Extra commands to be run after D-Bus activation.

**Type:** `list of string`

**Default:**

```nix
[
  "systemctl --user stop labwc-session.target"
  "systemctl --user start labwc-session.target"
]
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.systemd.variables`

Environment variables to be imported in the systemd & D-Bus user environment.

**Type:** `list of string`

**Default:**

```nix
[
  "DISPLAY"
  "WAYLAND_DISPLAY"
  "XDG_CURRENT_DESKTOP"
]
```

**Example:**

```nix
[
  "-all"
]
```

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.labwc.xwayland.enable`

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

**Declared in:** [home-manager/modules/services/window-managers/labwc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/labwc)

## `wayland.windowManager.niri.enable`

Whether to enable niri.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.enableDefaultConfig`

Whether to enable including niri's default config from the `package`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.package`

The niri package to use. Set to `null` to not add any niri package to your path.

**Type:** `null or package`

**Default:**

```nix
pkgs.niri
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.checkConfig`

If enabled and package is not null, validates the generated config file.

**Type:** `boolean`

**Default:**

```nix
wayland.windowManager.niri.package != null
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.extraConfig`

Extra configuration lines added to `$XDG_CONFIG_HOME/niri/config.kdl`.

By default, lines are appended after the generated configuration. To insert them before instead, use `lib.mkBefore`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
lib.mkMerge [
  (lib.mkBefore "// early config")
  "// late config"
]
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.portalPackage`

The xdg-desktop-portal-gnome package to use. The portal implementation to use with niri. Niri ships a portal configuration that prefers `gnome` and `gtk` portals. Set to `null` to not install any portal package.

**Type:** `null or package`

**Default:**

```nix
pkgs.xdg-desktop-portal-gnome
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.settings`

Configuration added to `$XDG_CONFIG_HOME/niri/config.kdl`. See <https://niri-wm.github.io/niri/Configuration%3A-Introduction.html> for the full list of options.

**Type:** `attribute set of (KDL value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # str/num/bool → single argument
  screenshot-path = "~/Screenshots/%Y-%m-%d %H-%M-%S.png";
  layout.gaps = 8;
  layout.shadow.draw-behind-window = true;

  # {} → leaf node
  prefer-no-csd = {};
  input.touchpad.tap = {};

  # _props → named properties: offset x=0 y=5
  layout.shadow.offset._props = { x = 0; y = 5; };

  # _children → ordered/repeated children
  layout.preset-column-widths._children = [
    { proportion = 0.33333; }
    { proportion = 0.5; }
  ];

  # _props + list args in binds
  binds = {
    "Mod+H".focus-column-left = {};
    "Mod+Return" = {
      _props.hotkey-overlay-title = "Open a Terminal";
      spawn = ["ghostty"];
    };
    "XF86AudioRaiseVolume" = {
      _props.allow-when-locked = true;
      spawn = ["wpctl" "set-volume" "@DEFAULT_AUDIO_SINK@" "5%+"];
    };
  };

  # _args for repeated/parameterized top-level nodes
  _children = [
    { workspace._args = ["chat"]; }
    { workspace._args = ["dev"]; }
    # _args + children
    { output = { _args = ["eDP-1"]; scale = 2.0; }; }
    # nested _children + _props
    {
      window-rule._children = [
        { match._props = { app-id = "firefox"; at-startup = true; }; }
        { open-on-workspace = "dev"; }
      ];
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.systemd.enable`

Whether to install niri's systemd units from the `package`, that are used by `niri-session`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.systemd.variables`

Environment variables to be imported in the systemd & D-Bus user environment. Not used by niri, as `niri-session` already imports all environment variables.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.niri.xwaylandSatellitePackage`

The xwayland-satellite package to use. With `xwayland-satellite` in the `$PATH`, niri can automatically start XWayland when needed. Set to `null` if you want to disable xwayland. See <https://niri-wm.github.io/niri/Xwayland.html>.

**Type:** `null or package`

**Default:**

```nix
pkgs.xwayland-satellite
```

**Declared in:** [home-manager/modules/services/window-managers/niri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/niri.nix)

## `wayland.windowManager.river.enable`

Whether to enable the river window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.package`

The river-classic package to use. Set to `null` to not add any river package to your path. This should be done if you want to use the NixOS river module to install river.

**Type:** `null or package`

**Default:**

```nix
pkgs.river-classic
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.extraConfig`

Extra lines appended to `$XDG_CONFIG_HOME/river/init`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  rivertile -view-padding 6 -outer-padding 6 &
''
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.extraSessionVariables`

Extra session variables set when running the compositor.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MOZ_ENABLE_WAYLAND = "1";
}
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.settings`

General settings given to `riverctl`.

**Type:** `River configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  border-width = 2;
  declare-mode = [
    "locked"
    "normal"
    "passthrough"
  ];
  input = {
    pointer-foo-bar = {
      accel-profile = "flat";
      events = true;
      pointer-accel = -0.3;
      tap = false;
    };
  };
  map = {
    normal = {
      "Alt Q" = "close";
    };
  };
  rule-add = {
    "-app-id" = {
      "'bar'" = "csd";
      "'float*'" = {
        "-title" = {
          "'foo'" = "float";
        };
      };
    };
  };
  set-cursor-warp = "on-output-change";
  set-repeat = "50 300";
  spawn = [
    "firefox"
    "'foot -a terminal'"
  ];
  xcursor-theme = "someGreatTheme 12";
}
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.systemd.enable`

Whether to enable `river-session.target` on river startup. This links to `graphical-session.target`}. Some important environment variables will be imported to systemd and D-Bus user environment before reaching the target, including

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `XDG_CURRENT_DESKTOP`
- `NIXOS_OZONE_WL`
- `XCURSOR_THEME`
- `XCURSOR_SIZE`

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.systemd.extraCommands`

Extra commands to be run after D-Bus activation.

**Type:** `list of string`

**Default:**

```nix
[
  "systemctl --user stop river-session.target"
  "systemctl --user start river-session.target"
]
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.systemd.variables`

Environment variables to be imported in the systemd & D-Bus user environment.

**Type:** `list of string`

**Default:**

```nix
[
  "DISPLAY"
  "WAYLAND_DISPLAY"
  "XDG_CURRENT_DESKTOP"
  "NIXOS_OZONE_WL"
  "XCURSOR_THEME"
  "XCURSOR_SIZE"
]
```

**Example:**

```nix
[
  "-all"
]
```

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.river.xwayland.enable`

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

**Declared in:** [home-manager/modules/services/window-managers/river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/river.nix)

## `wayland.windowManager.wayfire.enable`

Whether to enable Wayfire, a wayland compositor based on wlroots.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.package`

The wayfire package to use. Set to `null` to not add any wayfire package to your path. This should be done if you want to use the NixOS wayfire module to install wayfire.

**Type:** `null or package`

**Default:**

```nix
pkgs.wayfire
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.plugins`

Additional plugins to use with wayfire

**Type:** `list of package`

**Default:**

```nix
with pkgs.wayfirePlugins; [ wf-shell ]
```

**Example:**

```nix
with pkgs.wayfirePlugins; [
  wcm
  wf-shell
  wayfire-plugins-extra
];
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.settings`

Wayfire configuration written in Nix.

See <https://github.com/WayfireWM/wayfire/wiki/Configuration>

**Type:** `open submodule of attribute set of attribute set of (string or absolute path or boolean or signed integer or floating point number)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  command = {
    binding_terminal = "alacritty";
    command_terminal = "alacritty";
  };
  core = {
    plugins = "command expo cube";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.settings.core.plugins`

Load the specified plugins

**Type:** `strings concatenated with " "`

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.systemd.enable`

Whether to enable `wayfire-session.target` on wayfire startup. This links to `graphical-session.target`}. Some important environment variables will be imported to systemd and D-Bus user environment before reaching the target, including

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `XDG_CURRENT_DESKTOP`
- `NIXOS_OZONE_WL`
- `XCURSOR_THEME`
- `XCURSOR_SIZE`

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.systemd.extraCommands`

Extra commands to be run after D-Bus activation.

**Type:** `list of string`

**Default:**

```nix
[
  "systemctl --user stop wayfire-session.target"
  "systemctl --user start wayfire-session.target"
]
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.systemd.variables`

Environment variables to be imported in the systemd & D-Bus user environment.

**Type:** `list of string`

**Default:**

```nix
[
  "DISPLAY"
  "WAYLAND_DISPLAY"
  "XDG_CURRENT_DESKTOP"
  "NIXOS_OZONE_WL"
  "XCURSOR_THEME"
  "XCURSOR_SIZE"
]
```

**Example:**

```nix
[
  "-all"
]
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.wf-shell.enable`

Whether to enable Manage wf-shell Configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.wf-shell.package`

The wf-shell package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wayfirePlugins.wf-shell
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.wf-shell.settings`

Wf-shell configuration written in Nix.

See <https://github.com/WayfireWM/wf-shell/blob/master/wf-shell.ini.example>

**Type:** `attribute set of attribute set of (string or absolute path or boolean or signed integer or floating point number)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  panel = {
    autohide = true;
    widgets_left = "menu spacing4 launchers window-list";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)

## `wayland.windowManager.wayfire.xwayland.enable`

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

**Declared in:** [home-manager/modules/services/window-managers/wayfire.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/wayfire.nix)
