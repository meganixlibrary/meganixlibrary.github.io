---
title: "services.xserver.desktopManager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xserver.desktopManager"
license: "MIT"
options: 39
part_of: "services/xserver.md"
---

# services.xserver.desktopManager

## `services.xserver.desktopManager.cde.enable`

Whether to enable Common Desktop Environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/cde.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/cde.nix)

## `services.xserver.desktopManager.cde.extraPackages`

Extra packages to be installed system wide.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  xclock bitmap xlsfonts xfd xrefresh xload xwininfo xdpyinfo xwd xwud
]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/cde.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/cde.nix)

## `services.xserver.desktopManager.cinnamon.enable`

Whether to enable the cinnamon desktop manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/cinnamon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/cinnamon.nix)

## `services.xserver.desktopManager.cinnamon.extraGSettingsOverridePackages`

List of packages for which gsettings are overridden.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/cinnamon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/cinnamon.nix)

## `services.xserver.desktopManager.cinnamon.extraGSettingsOverrides`

Additional gsettings overrides.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/cinnamon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/cinnamon.nix)

## `services.xserver.desktopManager.cinnamon.sessionPath`

Additional list of packages to be added to the session search path. Useful for GSettings-conditional autostart.

Note that this should be a last resort; patching the package is preferred (see GPaste).

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.gpaste ]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/cinnamon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/cinnamon.nix)

## `services.xserver.desktopManager.enlightenment.enable`

Enable the Enlightenment desktop environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/enlightenment.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/enlightenment.nix)

## `services.xserver.desktopManager.kodi.enable`

Enable the kodi multimedia center.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/kodi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/kodi.nix)

## `services.xserver.desktopManager.kodi.package`

The kodi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kodi
```

**Example:**

```nix
kodi.withPackages (p: with p; [ jellyfin pvr-iptvsimple vfs-sftp ])
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/kodi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/kodi.nix)

## `services.xserver.desktopManager.lumina.enable`

Enable the Lumina desktop manager

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/lumina.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/lumina.nix)

## `services.xserver.desktopManager.lxqt.enable`

Whether to enable the LXQt desktop manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/lxqt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/lxqt.nix)

## `services.xserver.desktopManager.lxqt.extraPackages`

Extra packages to be installed system wide.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ xscreensaver ]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/lxqt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/lxqt.nix)

## `services.xserver.desktopManager.lxqt.iconThemePackage`

The package that provides a default icon theme.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.breeze-icons
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/lxqt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/lxqt.nix)

## `services.xserver.desktopManager.mate.enable`

Enable the MATE desktop environment

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/mate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/mate.nix)

## `services.xserver.desktopManager.mate.enableWaylandSession`

Whether to enable MATE Wayland session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/mate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/mate.nix)

## `services.xserver.desktopManager.mate.debug`

Whether to enable mate-session debug messages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/mate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/mate.nix)

## `services.xserver.desktopManager.mate.extraCajaExtensions`

Extra extensions to add to caja.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ caja-extensions ]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/mate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/mate.nix)

## `services.xserver.desktopManager.mate.extraPanelApplets`

Extra applets to add to mate-panel.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ mate-applets ]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/mate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/mate.nix)

## `services.xserver.desktopManager.retroarch.enable`

Whether to enable RetroArch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/retroarch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/retroarch.nix)

## `services.xserver.desktopManager.retroarch.package`

The retroarch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.retroarch
```

**Example:**

```nix
retroarch-full
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/retroarch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/retroarch.nix)

## `services.xserver.desktopManager.retroarch.extraArgs`

Extra arguments to pass to RetroArch.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
  "--host"
]
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/retroarch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/retroarch.nix)

## `services.xserver.desktopManager.runXdgAutostartIfNone`

Whether to run XDG autostart files for sessions without a desktop manager (with only a window manager), these sessions usually don't handle XDG autostart files by default.

Some services like `i18n.inputMethod` and `service.earlyoom` use XDG autostart files to start. If this option is not set to `true` and you are using a window manager without a desktop manager, you need to manually start them or running `dex` somewhere.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/none.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/none.nix)

## `services.xserver.desktopManager.surf-display.enable`

Whether to enable surf-display as a kiosk browser session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.surf-display.defaultWwwUri`

Default URI to display.

**Type:** `string`

**Default:**

```nix
"${pkgs.surf-display}/share/surf-display/empty-page.html"
```

**Example:**

```nix
"https://www.example.com/"
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.surf-display.extraConfig`

Extra configuration options to append to `/etc/default/surf-display`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # Enforce fixed resolution for all displays (default: not set):
  DEFAULT_RESOLUTION="1920x1080"
  
  # HTTP proxy URL, if needed (default: not set).
  HTTP_PROXY_URL="http://webcache:3128"
  
  # Configure individual display screens with host specific parameters:
  DISPLAYS['display-host-0']="www_uri=https://www.displayserver.comany.net/display-1/index.html"
  DISPLAYS['display-host-1']="www_uri=https://www.displayserver.comany.net/display-2/index.html"
  DISPLAYS['display-host-2']="www_uri=https://www.displayserver.comany.net/display-3/index.html|res=1920x1280"
  DISPLAYS['display-host-3']="www_uri=https://www.displayserver.comany.net/display-4/index.html"|res=1280x1024"
  DISPLAYS['display-host-local-file']="www_uri=file:///usr/share/doc/surf-display/empty-page.html"
''
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.surf-display.hideIdlePointer`

Hide idle mouse pointer.

**Type:** `string`

**Default:**

```nix
"yes"
```

**Example:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.surf-display.inactivityInterval`

Setting for internal inactivity timer to restart surf-display if the user goes inactive/idle to get a fresh session for the next user of the kiosk.

If this value is set to zero, the whole feature of restarting due to inactivity is disabled.

**Type:** `signed integer`

**Default:**

```nix
300
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.surf-display.pointerButtonMap`

Disable right and middle pointer device click in browser sessions while keeping scrolling wheels' functionality intact. See pointer subcommand on `man xmodmap` for details.

**Type:** `string`

**Default:**

```nix
"1 0 0 4 5 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0"
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.surf-display.screensaverSettings`

Screensaver settings, see `man 1 xset` for possible options.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/surf-display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/surf-display.nix)

## `services.xserver.desktopManager.wallpaper.enable`

The file `~/.background-image` is used as a background image. The `mode` option specifies the placement of this image onto your desktop. To disable this, set this option to `false`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/default.nix)

## `services.xserver.desktopManager.wallpaper.combineScreens`

When set to `true` the wallpaper will stretch across all screens. When set to `false` the wallpaper is duplicated to all screens.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/default.nix)

## `services.xserver.desktopManager.wallpaper.mode`

Possible values: `center`: Center the image on the background. If it is too small, it will be surrounded by a black border. `fill`: Like `scale`, but preserves aspect ratio by zooming the image until it fits. Either a horizontal or a vertical part of the image will be cut off. `max`: Like `fill`, but scale the image to the maximum size that fits the screen with black borders on one side. `scale`: Fit the file into the background without repeating it, cutting off stuff or using borders. But the aspect ratio is not preserved either. `tile`: Tile (repeat) the image in case it is too small for the screen.

**Type:** `one of "center", "fill", "max", "scale", "tile"`

**Default:**

```nix
"scale"
```

**Example:**

```nix
"fill"
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/default.nix)

## `services.xserver.desktopManager.xfce.enable`

Enable the Xfce desktop environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xfce.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xfce.nix)

## `services.xserver.desktopManager.xfce.enableScreensaver`

Enable the XFCE screensaver.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xfce.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xfce.nix)

## `services.xserver.desktopManager.xfce.enableWaylandSession`

Whether to enable the experimental Xfce Wayland session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xfce.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xfce.nix)

## `services.xserver.desktopManager.xfce.enableXfwm`

Enable the XFWM (default) window manager.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xfce.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xfce.nix)

## `services.xserver.desktopManager.xfce.noDesktop`

Don't install XFCE desktop components (xfdesktop and panel).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xfce.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xfce.nix)

## `services.xserver.desktopManager.xfce.waylandSessionCompositor`

Command line to run a Wayland compositor, defaults to `labwc --startup` if not specified. Note that `xfce4-session` will be passed to it as an argument, see `startxfce4 --help` for details.

Some compositors do not have an option equivalent to labwc's `--startup` and you might have to add xfce4-session somewhere in their configurations.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"wayfire"
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xfce.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xfce.nix)

## `services.xserver.desktopManager.xterm.enable`

Enable a xterm terminal as a desktop manager.

**Type:** `boolean`

**Default:**

```nix
versionOlder config.system.stateVersion "19.09" && config.services.xserver.enable;
```

**Declared in:** [nixos/modules/services/x11/desktop-managers/xterm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/desktop-managers/xterm.nix)
