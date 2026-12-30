---
title: "wayland.windowManager.sway"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/wayland.html#opt-wayland.windowManager.sway.enable"
license: "MIT"
options: 114
part_of: "wayland/windowManager.md"
---

# wayland.windowManager.sway

## `wayland.windowManager.sway.enable`

Whether to enable sway wayland compositor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.package`

Sway package to use. Will override the options 'wrapperFeatures', 'extraSessionCommands', and 'extraOptions'. Set to `null` to not add any Sway package to your path. This should be done if you want to use the NixOS Sway module to install Sway. Beware setting to `null` will also disable reloading Sway when new config is activated.

**Type:** `null or package`

**Default:**

```nix
${pkgs.sway}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.checkConfig`

If enabled, validates the generated config file.

**Type:** `boolean`

**Default:**

```nix
wayland.windowManager.sway.package != null
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config`

Sway configuration options.

**Type:** `null or (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.assigns`

An attribute set that assigns applications to workspaces based on criteria.

**Type:** `attribute set of list of attribute set of (string or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "0: extra" = [
    {
      class = "^Firefox$";
      window_role = "About";
    }
  ];
  "1: web" = [
    {
      class = "^Firefox$";
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars`

Sway bars settings blocks. Set to empty list to remove bars completely.

**Type:** `list of (submodule)`

**Default:**

```nix
see code
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors`

Bar color settings. All color classes can be specified using submodules with 'border', 'background', 'text', fields and RGB color hex-codes as values. See default values for the reference. Note that 'background', 'status', and 'separator' parameters take a single RGB value.

See <https://i3wm.org/docs/userguide.html#_colors>.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.activeWorkspace`

Border, background and text color for a workspace button when the workspace is active.

**Type:** `null or (submodule)`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.background`

Background color of the bar.

**Type:** `null or string`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.bindingMode`

Border, background and text color for the binding mode indicator

**Type:** `null or (submodule)`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.focusedBackground`

Background color of the bar on the currently focused monitor output.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#000000"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.focusedSeparator`

Text color to be used for the separator on the currently focused monitor output.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#666666"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.focusedStatusline`

Text color to be used for the statusline on the currently focused monitor output.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#ffffff"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.focusedWorkspace`

Border, background and text color for a workspace button when the workspace has focus.

**Type:** `null or (submodule)`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.inactiveWorkspace`

Border, background and text color for a workspace button when the workspace does not have focus and is not active.

**Type:** `null or (submodule)`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.separator`

Text color to be used for the separator.

**Type:** `null or string`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.statusline`

Text color to be used for the statusline.

**Type:** `null or string`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.colors.urgentWorkspace`

Border, background and text color for a workspace button when the workspace contains a window with the urgency hint set.

**Type:** `null or (submodule)`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.command`

Command that will be used to start a bar.

**Type:** `string`

**Default:**

```nix
i3bar
```

**Example:**

```nix
"\${pkgs.waybar}/bin/waybar"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.extraConfig`

Extra configuration lines for this bar.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.fonts`

Font configuration for this bar.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  names = [
    "DejaVu Sans Mono"
    "FontAwesome5Free"
  ];
  size = 11.0;
  style = "Bold Semi-Condensed";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.fonts.names`

List of font names list used for window titles. Only FreeType fonts are supported. The order here is important (e.g. icons font should go before the one used for text).

**Type:** `list of string`

**Default:**

```nix
[ "monospace" ]
```

**Example:**

```nix
[
  "FontAwesome"
  "Terminus"
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.fonts.size`

The font size to use for window titles.

**Type:** `floating point number or string`

**Default:**

```nix
8.0
```

**Example:**

```nix
11.5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.fonts.style`

The font style to use for window titles.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Bold Semi-Condensed"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.hiddenState`

The default bar mode when 'bar.mode' == 'hide'.

**Type:** `null or one of "hide", "show"`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.id`

Specifies the bar ID for the configured bar instance. If this option is missing, the ID is set to bar-x, where x corresponds to the position of the embedding bar block in the config file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.mode`

Bar visibility mode.

**Type:** `null or one of "dock", "hide", "invisible"`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.position`

The edge of the screen swaybar should show up.

**Type:** `null or one of "top", "bottom"`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.statusCommand`

Command that will be used to get status lines.

**Type:** `null or string`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.trayOutput`

Where to output tray.

**Type:** `null or string`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.trayPadding`

Sets the pixel padding of the system tray. This padding will surround the tray on all sides and between each item.

**Type:** `null or signed integer`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.workspaceButtons`

Whether workspace buttons should be shown or not.

**Type:** `null or boolean`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bars.*.workspaceNumbers`

Whether workspace numbers should be displayed within the workspace buttons.

**Type:** `null or boolean`

**Default:**

```nix
null for state version ≥ 20.09, as example otherwise
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bindkeysToCode`

Whether to make use of `--to-code` in keybindings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bindswitches`

Binds \<switch> to execute the sway command command on state changes. Supported switches are lid (laptop lid) and tablet (tablet mode) switches. Valid values for state are on, off and toggle. These switches are on when the device lid is shut and when tablet mode is active respectively. toggle is also supported to run a command both when the switch is toggled on or off. See sway(5).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
"No bindswitches by default"
```

**Example:**

```nix
let
  laptop = "eDP-1";
in
{
  "lid:on" = {
    reload = true;
    locked = true;
    action = "output ${laptop} disable";
  };
  "lid:off" = {
    reload = true;
    locked = true;
    action = "output ${laptop} enable";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bindswitches.<name>.action`

The sway command to execute on state changes

**Type:** `string`

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bindswitches.<name>.locked`

Unless the flag --locked is set, the command will not be run when a screen locking program is active. If there is a matching binding with and without --locked, the one with will be preferred when locked and the one without will be preferred when unlocked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.bindswitches.<name>.reload`

If the --reload flag is given, the binding will also be executed when the config is reloaded. toggle bindings will not be executed on reload. The --locked flag will operate as normal so if the config is reloaded while locked and --locked is not given, the binding will not be executed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors`

Color settings. All color classes can be specified using submodules with 'border', 'background', 'text', 'indicator' and 'childBorder' fields and RGB color hex-codes as values. See default values for the reference. Note that 'sway.config.colors.background' parameter takes a single RGB value.

See <https://i3wm.org/docs/userguide.html#_changing_colors>.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors.background`

Background color of the window. Only applications which do not cover the whole area expose the color.

**Type:** `string`

**Default:**

```nix
"#ffffff"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors.focused`

A window which currently has the focus.

**Type:** `submodule`

**Default:**

```nix
{
  background = "#285577";
  border = "#4c7899";
  childBorder = "#285577";
  indicator = "#2e9ef4";
  text = "#ffffff";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors.focusedInactive`

A window which is the focused one of its container, but it does not have the focus at the moment.

**Type:** `submodule`

**Default:**

```nix
{
  background = "#5f676a";
  border = "#333333";
  childBorder = "#5f676a";
  indicator = "#484e50";
  text = "#ffffff";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors.placeholder`

Background and text color are used to draw placeholder window contents (when restoring layouts). Border and indicator are ignored.

**Type:** `submodule`

**Default:**

```nix
{
  background = "#0c0c0c";
  border = "#000000";
  childBorder = "#0c0c0c";
  indicator = "#000000";
  text = "#ffffff";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors.unfocused`

A window which is not focused.

**Type:** `submodule`

**Default:**

```nix
{
  background = "#222222";
  border = "#333333";
  childBorder = "#222222";
  indicator = "#292d2e";
  text = "#888888";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.colors.urgent`

A window which has its urgency hint activated.

**Type:** `submodule`

**Default:**

```nix
{
  background = "#900000";
  border = "#2f343a";
  childBorder = "#900000";
  indicator = "#900000";
  text = "#ffffff";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.defaultWorkspace`

The default workspace to show when sway is launched. This must to correspond to the value of the keybinding of the default workspace.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"workspace number 9"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.down`

Home row direction key for moving down.

**Type:** `string`

**Default:**

```nix
"j"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.floating`

Floating window settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.floating.border`

Floating windows border width.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.floating.criteria`

List of criteria for windows that should be opened in a floating mode.

**Type:** `list of attribute set of (string or boolean)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    title = "Steam - Update News";
  }
  {
    class = "Pavucontrol";
  }
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.floating.modifier`

Modifier key or keys that can be used to drag floating windows.

**Type:** `string`

**Default:**

```nix
"sway.config.modifier"
```

**Example:**

```nix
"Mod4"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.floating.titlebar`

Whether to show floating window titlebars.

**Type:** `boolean`

**Default:**

```nix
''
  true for state version ≥ 23.05
  false for state version < 23.05
''
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.focus`

Focus related settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.focus.followMouse`

Whether focus should follow the mouse.

**Type:** `one of "yes", "no", "always" or boolean`

**Default:**

```nix
"yes"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.focus.mouseWarping`

Whether mouse cursor should be warped to the center of the window when switching focus to a window on a different output.

**Type:** `boolean or one of "container", "output"`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.focus.newWindow`

This option modifies focus behavior on new window activation.

See <https://i3wm.org/docs/userguide.html#focus_on_window_activation>

**Type:** `one of "smart", "urgent", "focus", "none"`

**Default:**

```nix
"smart"
```

**Example:**

```nix
"none"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.focus.wrapping`

Whether the window focus commands automatically wrap around the edge of containers.

See <https://i3wm.org/docs/userguide.html#_focus_wrapping>

**Type:** `one of "yes", "no", "force", "workspace"`

**Default:**

```nix
"no"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.fonts`

Font configuration for window titles, nagbar...

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  names = [
    "DejaVu Sans Mono"
    "FontAwesome5Free"
  ];
  size = 11.0;
  style = "Bold Semi-Condensed";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.fonts.names`

List of font names list used for window titles. Only FreeType fonts are supported. The order here is important (e.g. icons font should go before the one used for text).

**Type:** `list of string`

**Default:**

```nix
[ "monospace" ]
```

**Example:**

```nix
[
  "FontAwesome"
  "Terminus"
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.fonts.size`

The font size to use for window titles.

**Type:** `floating point number or string`

**Default:**

```nix
8.0
```

**Example:**

```nix
11.5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.fonts.style`

The font style to use for window titles.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Bold Semi-Condensed"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps`

Gaps related settings.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.bottom`

Bottom gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.horizontal`

Horizontal gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.inner`

Inner gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
12
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.left`

Left gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.outer`

Outer gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.right`

Right gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.smartBorders`

This option controls whether to disable container borders on workspace with a single container.

**Type:** `one of "on", "off", "no_gaps"`

**Default:**

```nix
"off"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.smartGaps`

This option controls whether to disable all gaps (outer and inner) on workspace with a single container.

**Type:** `boolean or one of "on", "off", "inverse_outer"`

**Default:**

```nix
"off"
```

**Example:**

```nix
"on"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.top`

Top gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.gaps.vertical`

Vertical gaps value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.input`

An attribute set that defines input modules. See `sway-input(5)` for options.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "*" = {
    xkb_variant = "dvorak";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.keybindings`

An attribute set that assigns a key press to an action using a key symbol. See <https://i3wm.org/docs/userguide.html#keybindings>.

Consider to use `lib.mkOptionDefault` function to extend or override default keybindings instead of specifying all of them from scratch.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
"Default sway keybindings."
```

**Example:**

```nix
let
  modifier = config.wayland.windowManager.sway.config.modifier;
in lib.mkOptionDefault {
  "${modifier}+Return" = "exec ${cfg.config.terminal}";
  "${modifier}+Shift+q" = "kill";
  "${modifier}+d" = "exec ${cfg.config.menu}";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.keycodebindings`

An attribute set that assigns keypress to an action using key code. See <https://i3wm.org/docs/userguide.html#keybindings>.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "214" = "exec /bin/script.sh";
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.left`

Home row direction key for moving left.

**Type:** `string`

**Default:**

```nix
"h"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.menu`

Default launcher to use.

**Type:** `string`

**Default:**

```nix
${pkgs.dmenu}/bin/dmenu_path | ${pkgs.dmenu}/bin/dmenu | ${pkgs.findutils}/bin/xargs swaymsg exec --
```

**Example:**

```nix
"bemenu-run"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.modes`

An attribute set that defines binding modes and keybindings inside them

Only basic keybinding is supported (bindsym keycomb action), for more advanced setup use 'sway.extraConfig'.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{
  resize = {
    # Binds arrow keys to resizing commands
    ${cfg.config.left}" = "resize shrink width 10 px";
    ${cfg.config.down}" = "resize grow height 10 px";
    ${cfg.config.up}" = "resize shrink height 10 px";
    ${cfg.config.right}" = "resize grow width 10 px";

    "Left" = "resize shrink width 10 px";
    "Down" = "resize grow height 10 px";
    "Up" = "resize shrink height 10 px";
    "Right" = "resize grow width 10 px";

    # Exit resize mode
    "Escape" = "mode default";
    "Return" = "mode default";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.modifier`

Modifier key that is used for all default keybindings.

**Type:** `one of "Shift", "Control", "Mod1", "Mod2", "Mod3", "Mod4", "Mod5" or string`

**Default:**

```nix
"Mod1"
```

**Example:**

```nix
"Mod4"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.output`

An attribute set that defines output modules. See `sway-output(5)` for options.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HDMI-A-2 = {
    bg = "~/path/to/background.png fill";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.right`

Home row direction key for moving right.

**Type:** `string`

**Default:**

```nix
"l"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.seat`

An attribute set that defines seat modules. See `sway-input(5)` for options.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "*" = {
    hide_cursor = "when-typing enable";
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.startup`

Commands that should be executed at startup.

See <https://i3wm.org/docs/userguide.html#_automatically_starting_applications_on_i3_startup>.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
{ command = "systemctl --user restart waybar"; always = true; }
{ command = "dropbox start"; }
{ command = "firefox"; }
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.startup.*.always`

Whether to run command on each sway restart.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.startup.*.command`

Command that will be executed on startup.

**Type:** `string`

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.terminal`

Default terminal to run.

**Type:** `string`

**Default:**

```nix
${pkgs.foot}/bin/foot
```

**Example:**

```nix
"alacritty"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.up`

Home row direction key for moving up.

**Type:** `string`

**Default:**

```nix
"k"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window`

Window titlebar and border settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window.border`

Window border width.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window.commands`

List of commands that should be executed on specific windows. See `for_window` swaywm option documentation.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    command = "border pixel 1";
    criteria = {
      class = "XTerm";
    };
  }
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window.commands.*.command`

Swaywm command to execute.

**Type:** `string`

**Example:**

```nix
"border pixel 1"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window.commands.*.criteria`

Criteria of the windows on which command should be executed.

A value of `true` is equivalent to using an empty criteria (which is different from an empty string criteria).

**Type:** `attribute set of (string or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  title = "x200: ~/work";
  floating = true;
};
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window.hideEdgeBorders`

Hide window borders adjacent to the screen edges.

**Type:** `one of "none", "vertical", "horizontal", "both", "smart", "smart_no_gaps", "--i3 none", "--i3 vertical", "--i3 horizontal", "--i3 both", "--i3 smart", "--i3 smart_no_gaps"`

**Default:**

```nix
"none"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.window.titlebar`

Whether to show window titlebars.

**Type:** `boolean`

**Default:**

```nix
''
  true for state version ≥ 23.05
  false for state version < 23.05
''
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.workspaceAutoBackAndForth`

Assume you are on workspace "1: www" and switch to "2: IM" using mod+2 because somebody sent you a message. You don’t need to remember where you came from now, you can just press \$mod+2 again to switch back to "1: www".

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.workspaceLayout`

The mode in which new containers on workspace level will start.

**Type:** `one of "default", "stacking", "tabbed"`

**Default:**

```nix
"default"
```

**Example:**

```nix
"tabbed"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.workspaceOutputAssign`

Assign workspaces to outputs.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.workspaceOutputAssign.*.output`

Name(s) of the output(s) from `swaymsg -t get_outputs`.

**Type:** `string or list of string`

**Default:**

```nix
""
```

**Example:**

```nix
"eDP"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.config.workspaceOutputAssign.*.workspace`

Name of the workspace to assign.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Web"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.extraConfig`

Extra configuration lines to add to ~/.config/sway/config.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.extraConfigEarly`

Like extraConfig, except lines are added to ~/.config/sway/config before all other configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.extraOptions`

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
  "--my-next-gpu-wont-be-nvidia"
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.extraSessionCommands`

Shell commands executed just before Sway is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  export SDL_VIDEODRIVER=wayland
  # needs qt5.qtwayland in systemPackages
  export QT_QPA_PLATFORM=wayland
  export QT_WAYLAND_DISABLE_WINDOWDECORATION="1"
  # Fix for some Java AWT applications (e.g. Android Studio),
  # use this if they aren't displayed properly:
  export _JAVA_AWT_WM_NONREPARENTING=1
''
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.swaynag.enable`

Whether to enable configuration of swaynag, a lightweight error bar for sway.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/swaynag.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/swaynag.nix)

## `wayland.windowManager.sway.swaynag.settings`

Configuration written to `$XDG_CONFIG_HOME/swaynag/config`.

See `swaynag(5)` for a list of available options and an example configuration. Note, configurations declared under `<config>` will override the default type values of swaynag.

**Type:** `attribute set of attribute set of (Swaynag config atom (null, bool, int, float, str))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "<config>" = {
    edge = "bottom";
    font = "Dina 12";
  };

  green = {
    edge = "top";
    background = "00AA00";
    text = "FFFFFF";
    button-background = "00CC00";
    message-padding = 10;
  };
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/swaynag.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/swaynag.nix)

## `wayland.windowManager.sway.systemd.enable`

Whether to enable `sway-session.target` on sway startup. This links to `graphical-session.target`. Some important environment variables will be imported to systemd and dbus user environment before reaching the target, including

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `SWAYSOCK`
- `XDG_CURRENT_DESKTOP`
- `XDG_SESSION_ID`
- `XDG_SESSION_TYPE`
- `NIXOS_OZONE_WL`
- `XCURSOR_THEME`
- `XCURSOR_SIZE` You can extend this list using the `systemd.variables` option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.systemd.dbusImplementation`

The D-Bus implementation used on the system. This affects which tool is used to import environment variables when starting the Sway session. On NixOS, this should match the value of the option [`services.dbus.implementation` (NixOS)](https://nixos.org/manual/nixos/stable/options#opt-services.dbus.implementation). When set to `dbus`, `dbus-update-activation-environment --systemd <variables>` is run. Otherwise, when set to `broker`, `systemctl --user import-environment <variables>` is run. See <https://github.com/swaywm/sway/wiki#systemd-and-dbus-activation-environments> for more documentation.

**Type:** `one of "dbus", "broker"`

**Default:**

```nix
"dbus"
```

**Example:**

```nix
"broker"
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.systemd.extraCommands`

Extra commands to run after D-Bus activation.

**Type:** `list of string`

**Default:**

```nix
[
  "systemctl --user reset-failed"
  "systemctl --user start sway-session.target"
  "swaymsg -mt subscribe '[]' || true"
  "systemctl --user stop sway-session.target"
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.systemd.variables`

Environment variables imported into the systemd and D-Bus user environment.

**Type:** `list of string`

**Default:**

```nix
[
  "DISPLAY"
  "WAYLAND_DISPLAY"
  "SWAYSOCK"
  "XDG_CURRENT_DESKTOP"
  "XDG_SESSION_ID"
  "XDG_SESSION_TYPE"
  "NIXOS_OZONE_WL"
  "XCURSOR_THEME"
  "XCURSOR_SIZE"
]
```

**Example:**

```nix
[
  "--all"
]
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.systemd.xdgAutostart`

Whether to enable autostart of applications using `systemd-xdg-autostart-generator(8)` .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.wrapperFeatures`

Attribute set of features to enable in the wrapper.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gtk = true;
}
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.wrapperFeatures.base`

Whether to make use of the base wrapper to execute extra session commands and prepend a dbus-run-session to the sway command.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.wrapperFeatures.gtk`

Whether to make use of the wrapGAppsHook wrapper to execute sway with required environment variables for GTK applications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)

## `wayland.windowManager.sway.xwayland`

Enable xwayland, which is needed for the default configuration of sway.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/window-managers/i3-sway/sway.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/window-managers/i3-sway/sway.nix)
