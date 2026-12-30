---
title: "services.xserver.displayManager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xserver.displayManager"
license: "MIT"
options: 58
part_of: "services/xserver.md"
---

# services.xserver.displayManager

## `services.xserver.displayManager.lightdm.enable`

Whether to enable lightdm as the display manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.autoLogin.timeout`

Show the greeter for this many seconds before automatic login occurs.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.background`

The background image or color to use.

**Type:** `absolute path or string matching the pattern ^#[0-9A-Fa-f]{6}$`

**Default:**

```nix
pkgs.nixos-artwork.wallpapers.simple-dark-gray-bottom.gnomeFilePath
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.extraConfig`

Extra lines to append to LightDM section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  user-authority-in-system-dir = true
''
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.extraSeatDefaults`

Extra lines to append to SeatDefaults section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  greeter-show-manual-login=true
''
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.greeter.enable`

If set to false, run lightdm in greeterless mode. This only works if autologin is enabled and autoLogin.timeout is zero.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.greeter.package`

The LightDM greeter to login via. The package should be a directory containing a .desktop file matching the name in the 'name' option.

**Type:** `package`

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.greeter.name`

The name of a .desktop file in the directory specified in the 'package' option.

**Type:** `string`

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.enable`

Whether to enable lightdm-gtk-greeter as the lightdm greeter.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.clock-format`

Clock format string (as expected by strftime, e.g. "%H:%M") to use with the lightdm gtk greeter panel.

If set to null the default clock format is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"%F"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.cursorTheme.package`

The adwaita-icon-theme package to use.

**Type:** `package`

**Default:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.cursorTheme.name`

Name of the cursor theme to use for the lightdm-gtk-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.cursorTheme.size`

Size of the cursor theme to use for the lightdm-gtk-greeter.

**Type:** `signed integer`

**Default:**

```nix
16
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.extraConfig`

Extra configuration that should be put in the lightdm-gtk-greeter.conf configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.iconTheme.package`

The adwaita-icon-theme package to use.

**Type:** `package`

**Default:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.iconTheme.name`

Name of the icon theme to use for the lightdm-gtk-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.indicators`

List of allowed indicator modules to use for the lightdm gtk greeter panel.

Built-in indicators include "~a11y", "~language", "~session", "~power", "~clock", "~host", "~spacer". Unity indicators can be represented by short name (e.g. "sound", "power"), service file name, or absolute path.

If set to null the default indicators are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "~host"
  "~spacer"
  "~clock"
  "~spacer"
  "~session"
  "~language"
  "~a11y"
  "~power"
]
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.theme.package`

The gnome-themes-extra package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gnome-themes-extra
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.gtk.theme.name`

Name of the theme to use for the lightdm-gtk-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/gtk.nix)

## `services.xserver.displayManager.lightdm.greeters.lomiri.enable`

Whether to enable lomiri's greeter as the lightdm greeter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/lomiri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/lomiri.nix)

## `services.xserver.displayManager.lightdm.greeters.mini.enable`

Whether to enable lightdm-mini-greeter as the lightdm greeter.

Note that this greeter starts only the default X session. You can configure the default X session using [`services.displayManager.defaultSession`](../displayManager.md#servicesdisplaymanagerdefaultsession).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/mini.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/mini.nix)

## `services.xserver.displayManager.lightdm.greeters.mini.extraConfig`

Extra configuration that should be put in the lightdm-mini-greeter.conf configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/mini.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/mini.nix)

## `services.xserver.displayManager.lightdm.greeters.mini.user`

The user to login as.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/mini.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/mini.nix)

## `services.xserver.displayManager.lightdm.greeters.mobile.enable`

Whether to enable lightdm-mobile-greeter as the lightdm greeter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/mobile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/mobile.nix)

## `services.xserver.displayManager.lightdm.greeters.pantheon.enable`

Whether to enable elementary-greeter as the lightdm greeter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/pantheon.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.enable`

Whether to enable lightdm-slick-greeter as the lightdm greeter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.cursorTheme.package`

The adwaita-icon-theme package to use.

**Type:** `package`

**Default:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.cursorTheme.name`

Name of the cursor theme to use for the lightdm-slick-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.cursorTheme.size`

Size of the cursor theme to use for the lightdm-slick-greeter.

**Type:** `signed integer`

**Default:**

```nix
24
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.draw-user-backgrounds`

Whether to enable draw user backgrounds.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.extraConfig`

Extra configuration that should be put in the lightdm-slick-greeter.conf configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.font.package`

The ubuntu-classic package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ubuntu-classic
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.font.name`

Name of the font to use.

**Type:** `string`

**Default:**

```nix
"Ubuntu 11"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.iconTheme.package`

The adwaita-icon-theme package to use.

**Type:** `package`

**Default:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.iconTheme.name`

Name of the icon theme to use for the lightdm-slick-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.theme.package`

The gnome-themes-extra package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gnome-themes-extra
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.slick.theme.name`

Name of the theme to use for the lightdm-slick-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/slick.nix)

## `services.xserver.displayManager.lightdm.greeters.tiny.enable`

Whether to enable lightdm-tiny-greeter as the lightdm greeter.

Note that this greeter starts only the default X session. You can configure the default X session using [`services.displayManager.defaultSession`](../displayManager.md#servicesdisplaymanagerdefaultsession).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix)

## `services.xserver.displayManager.lightdm.greeters.tiny.extraConfig`

Section to describe style and ui.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix)

## `services.xserver.displayManager.lightdm.greeters.tiny.label.pass`

The string to represent the pass_text label.

**Type:** `string`

**Default:**

```nix
"Password"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix)

## `services.xserver.displayManager.lightdm.greeters.tiny.label.user`

The string to represent the user_text label.

**Type:** `string`

**Default:**

```nix
"Username"
```

**Declared in:** [nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/lightdm-greeters/tiny.nix)

## `services.xserver.displayManager.session`

List of sessions supported with the command used to start each session. Each session script can set the `waitPID` shell variable to make this script wait until the end of the user session. Each script is used to define either a window manager or a desktop manager. These can be differentiated by setting the attribute `manage` either to `"window"` or `"desktop"`.

The list of desktop manager and window manager should appear inside the display manager with the desktop manager name followed by the window manager name.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ { manage = "desktop";
    name = "xterm";
    start = ''
      ${pkgs.xterm}/bin/xterm -ls &
      waitPID=$!
    '';
  }
]
```

**Declared in:** [nixos/modules/services/x11/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/default.nix)

## `services.xserver.displayManager.sessionCommands`

Shell commands executed just before the window or desktop manager is started. These commands are not currently sourced for Wayland sessions.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  xmessage "Hello World!" &
''
```

**Declared in:** [nixos/modules/services/x11/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/default.nix)

## `services.xserver.displayManager.setupCommands`

Shell commands executed just after the X server has started.

This option is only effective for display managers for which this feature is supported; currently these are LightDM, GDM and SDDM.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/default.nix)

## `services.xserver.displayManager.startx.enable`

Whether to enable the dummy "startx" pseudo-display manager, which allows users to start X manually via the `startx` command from a virtual terminal.

> **Note:** The X server will run under the current user, not as root.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/startx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/startx.nix)

## `services.xserver.displayManager.startx.extraCommands`

Shell commands to be added to the system-wide xinitrc script.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/display-managers/startx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/startx.nix)

## `services.xserver.displayManager.startx.generateScript`

Whether to generate the system-wide xinitrc script (/etc/X11/xinit/xinitrc). This script will take care of setting up the session for systemd user services, running the window manager and cleaning up on exit.

> **Note:** This script will only be used by `startx` when both `.xinitrc` does not exists and the `XINITRC` environment variable is unset.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/startx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/startx.nix)

## `services.xserver.displayManager.sx.enable`

Whether to enable the "sx" pseudo-display manager, which allows users to start manually via the "sx" command from a vt shell. The X server runs under the user's id, not as root. The user must provide a ~/.config/sx/sxrc file containing session startup commands, see `sx(1)`. This is not automatically generated from the desktopManager and windowManager settings. sx doesn't have a way to directly set X server flags, but it can be done by overriding its xorg-server dependency.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/sx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/sx.nix)

## `services.xserver.displayManager.sx.package`

The sx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sx
```

**Declared in:** [nixos/modules/services/x11/display-managers/sx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/sx.nix)

## `services.xserver.displayManager.sx.addAsSession`

Whether to add sx as a display manager session. Keep in mind that sx expects to be run from a TTY, so it may not work in your display manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/sx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/sx.nix)

## `services.xserver.displayManager.xpra.enable`

Whether to enable xpra as display manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/display-managers/xpra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/xpra.nix)

## `services.xserver.displayManager.xpra.auth`

Authentication to use when connecting to xpra

**Type:** `string`

**Default:**

```nix
"pam"
```

**Example:**

```nix
"password:value=mysecret"
```

**Declared in:** [nixos/modules/services/x11/display-managers/xpra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/xpra.nix)

## `services.xserver.displayManager.xpra.bindTcp`

Bind xpra to TCP

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1:10000"
```

**Example:**

```nix
"0.0.0.0:10000"
```

**Declared in:** [nixos/modules/services/x11/display-managers/xpra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/xpra.nix)

## `services.xserver.displayManager.xpra.desktop`

Start a desktop environment instead of seamless mode

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"gnome-shell"
```

**Declared in:** [nixos/modules/services/x11/display-managers/xpra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/xpra.nix)

## `services.xserver.displayManager.xpra.extraOptions`

Extra xpra options

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/x11/display-managers/xpra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/xpra.nix)

## `services.xserver.displayManager.xpra.pulseaudio`

Whether to enable pulseaudio audio streaming.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/display-managers/xpra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/xpra.nix)

## `services.xserver.displayManager.xserverArgs`

List of arguments for the X server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-ac"
  "-logverbose"
  "-verbose"
  "-nolisten tcp"
]
```

**Declared in:** [nixos/modules/services/x11/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/default.nix)

## `services.xserver.displayManager.xserverBin`

Path to the X server used by display managers.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/x11/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/display-managers/default.nix)
