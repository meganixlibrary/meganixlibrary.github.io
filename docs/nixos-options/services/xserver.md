---
title: "services.xserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xserver"
license: "MIT"
options: 85
---

# services.xserver

**Parts of this page:**

- [services.xserver.desktopManager](xserver/desktopManager.md): 39 options
- [services.xserver.displayManager](xserver/displayManager.md): 58 options
- [services.xserver.windowManager](xserver/windowManager.md): 83 options

## `services.xserver.enable`

Whether to enable the X server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.enableCtrlAltBackspace`

Whether to enable the DontZap option, which binds Ctrl+Alt+Backspace to forcefully kill X. This can lead to data loss and is disabled by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.enableTCP`

Whether to allow the X server to accept TCP connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.enableTearFree`

Whether to enable the TearFree option in the first Device section.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.autoRepeatDelay`

Sets the autorepeat delay (length of time in milliseconds that a key must be depressed before autorepeat starts).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.autoRepeatInterval`

Sets the autorepeat interval (length of time in milliseconds that should elapse between autorepeat-generated keystrokes).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.autorun`

Whether to start the X server automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.config`

The contents of the configuration file of the X server (`xorg.conf`).

This option is set by multiple modules, and the configs are concatenated together.

In Xorg configs the last config entries take precedence, so you may want to use `lib.mkAfter` on this option to override NixOS's defaults.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.defaultDepth`

Default colour depth.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
8
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.deviceSection`

Contents of the first Device section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"VideoRAM 131072"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.digimend.enable`

Whether to enable the digimend drivers for Huion/XP-Pen/etc. tablets.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/hardware/digimend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/digimend.nix)

## `services.xserver.display`

Display number for the X server.

**Type:** `null or signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.dpi`

Force global DPI resolution to use for X server. It's recommended to use this only when DPI is detected incorrectly; also consider using `Monitor` section in configuration file instead.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.excludePackages`

Which X11 packages to exclude from the default environment

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.xterm ]
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.exportConfiguration`

Whether to symlink the X server configuration under `/etc/X11/xorg.conf`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.extraConfig`

Additional contents (sections) included in the X server configuration file

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.extraDisplaySettings`

Lines to be added to every Display subsection of the Screen section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"Virtual 2048 2048"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.filesSection`

Contents of the first `Files` section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"FontPath \"/path/to/my/fonts\""
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.fontPath`

Set the X server FontPath. Defaults to null, which means the compiled in defaults will be used. See man xorg.conf for details.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"unix/:7100"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.imwheel.enable`

Whether to enable IMWheel service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/imwheel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/imwheel.nix)

## `services.xserver.imwheel.extraOptions`

Additional command-line arguments to pass to `imwheel`.

**Type:** `list of string`

**Default:**

```nix
[
  "--buttons=45"
]
```

**Example:**

```nix
[
  "--debug"
]
```

**Declared in:** [nixos/modules/services/x11/imwheel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/imwheel.nix)

## `services.xserver.imwheel.rules`

Window class translation rules. /etc/X11/imwheelrc is generated based on this config which means this config is global for all users. See [official man pages](https://imwheel.sourceforge.net/imwheel.1.html) for more information.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ".*" = ''
    None,      Up,   Button4, 8
    None,      Down, Button5, 8
    Shift_L,   Up,   Shift_L|Button4, 4
    Shift_L,   Down, Shift_L|Button5, 4
    Control_L, Up,   Control_L|Button4
    Control_L, Down, Control_L|Button5
  '';
}
```

**Declared in:** [nixos/modules/services/x11/imwheel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/imwheel.nix)

## `services.xserver.inputClassSections`

Content of additional InputClass sections of the X server configuration file.

**Type:** `list of strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ ''
    Identifier      "Trackpoint Wheel Emulation"
    MatchProduct    "ThinkPad USB Keyboard with TrackPoint"
    Option          "EmulateWheel"          "true"
    Option          "EmulateWheelButton"    "2"
    Option          "Emulate3Buttons"       "false"
  ''
]
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.logFile`

Controls the file Xorg logs to.

The default of `/dev/null` is set so that systemd services (like `displayManagers`) only log to the journal and don't create their own log files.

Setting this to `null` will not pass the `-logfile` argument to Xorg which allows it to log to its default logfile locations instead (see `man Xorg`). You probably only want this behaviour when running Xorg manually (e.g. via `startx`).

**Type:** `null or string`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/log/Xorg.0.log"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.moduleSection`

Contents of the Module section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  SubSection "extmod"
  EndSubsection
''
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.modules`

Packages to be added to the module search path of the X server.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.xf86-input-wacom ]
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.monitorSection`

Contents of the first Monitor section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"HorizSync 28-49"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.resolutions`

The screen resolutions for the X server. The first element is the default resolution. If this list is empty, the X server will automatically configure the resolution.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    x = 1600;
    y = 1200;
  }
  {
    x = 1024;
    y = 786;
  }
]
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.screenSection`

Contents of the first Screen section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  Option "RandRRotation" "on"
''
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.serverFlagsSection`

Contents of the ServerFlags section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  Option "BlankTime" "0"
  Option "StandbyTime" "0"
  Option "SuspendTime" "0"
  Option "OffTime" "0"
''
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.serverLayoutSection`

Contents of the ServerLayout section of the X server configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  Option "AIGLX" "true"
''
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.synaptics.enable`

Whether to enable touchpad support. Deprecated: Consider services.libinput.enable.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.accelFactor`

Cursor acceleration (how fast speed increases from minSpeed to maxSpeed).

**Type:** `null or string`

**Default:**

```nix
"0.001"
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.additionalOptions`

Additional options for synaptics touchpad driver.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  Option "RTCornerButton" "2"
  Option "RBCornerButton" "3"
''
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.buttonsMap`

Remap touchpad buttons.

**Type:** `list of signed integer`

**Default:**

```nix
[
  1
  2
  3
]
```

**Example:**

```nix
[
  1
  3
  2
]
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.dev`

Path for touchpad device. Set to null to apply to any auto-detected touchpad.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/input/event0"
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.fingersMap`

Remap several-fingers taps.

**Type:** `list of signed integer`

**Default:**

```nix
[
  1
  2
  3
]
```

**Example:**

```nix
[
  1
  3
  2
]
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.horizEdgeScroll`

Whether to enable horizontal edge drag-scrolling.

**Type:** `boolean`

**Default:**

```nix
! config.services.xserver.synaptics.horizTwoFingerScroll
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.horizTwoFingerScroll`

Whether to enable horizontal two-finger drag-scrolling.

**Type:** `boolean`

**Default:**

```nix
config.services.xserver.synaptics.twoFingerScroll
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.horizontalScroll`

Whether to enable horizontal scrolling (on touchpad)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.maxSpeed`

Cursor speed factor for highest-speed finger motion.

**Type:** `null or string`

**Default:**

```nix
"1.0"
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.minSpeed`

Cursor speed factor for precision finger motion.

**Type:** `null or string`

**Default:**

```nix
"0.6"
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.palmDetect`

Whether to enable palm detection (hardware support required)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.palmMinWidth`

Minimum finger width at which touch is considered a palm

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.palmMinZ`

Minimum finger pressure at which touch is considered a palm

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
20
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.scrollDelta`

Move distance of the finger for a scroll event.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
75
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.tapButtons`

Whether to enable tap buttons.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.twoFingerScroll`

Whether to enable two-finger drag-scrolling. Overridden by horizTwoFingerScroll and vertTwoFingerScroll.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.vertEdgeScroll`

Whether to enable vertical edge drag-scrolling.

**Type:** `boolean`

**Default:**

```nix
! config.services.xserver.synaptics.vertTwoFingerScroll
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.synaptics.vertTwoFingerScroll`

Whether to enable vertical two-finger drag-scrolling.

**Type:** `boolean`

**Default:**

```nix
config.services.xserver.synaptics.twoFingerScroll
```

**Declared in:** [nixos/modules/services/x11/hardware/synaptics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/synaptics.nix)

## `services.xserver.terminateOnReset`

Whether to terminate X upon server reset.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.updateDbusEnvironment`

Whether to update the DBus activation environment after launching the desktop manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.upscaleDefaultCursor`

Upscale the default X cursor to be more visible on high-density displays. Requires `config.services.xserver.dpi` to be set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.verbose`

Controls verbosity of X logging.

**Type:** `null or signed integer`

**Default:**

```nix
3
```

**Example:**

```nix
7
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.videoDriver`

The name of the video driver for your graphics card. This option is obsolete; please set the [`services.xserver.videoDrivers`](#servicesxservervideodrivers) instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"i810"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.videoDrivers`

The names of the video drivers the configuration supports. They will be tried in order until one that supports your card is found. Don't combine those with "incompatible" OpenGL implementations, e.g. free ones (mesa-based) with proprietary ones.

For unfree "nvidia\*", the supported GPU lists are on https://www.nvidia.com/object/unix.html

**Type:** `list of string`

**Default:**

```nix
[
  "modesetting"
  "fbdev"
]
```

**Example:**

```nix
[
  "nvidia"
  "amdgpu"
]
```

**Related packages:**

- [amdgpu aka `pkgs.xf86-video-amdgpu`](https://search.nixos.org/packages?show=xf86-video-amdgpu&sort=relevance&query=xf86-video-amdgpu)
- [apm aka `pkgs.xf86-video-apm`](https://search.nixos.org/packages?show=xf86-video-apm&sort=relevance&query=xf86-video-apm)
- [ark aka `pkgs.xf86-video-ark`](https://search.nixos.org/packages?show=xf86-video-ark&sort=relevance&query=xf86-video-ark)
- [ast aka `pkgs.xf86-video-ast`](https://search.nixos.org/packages?show=xf86-video-ast&sort=relevance&query=xf86-video-ast)
- [ati aka `pkgs.xf86-video-ati`](https://search.nixos.org/packages?show=xf86-video-ati&sort=relevance&query=xf86-video-ati)
- [chips aka `pkgs.xf86-video-chips`](https://search.nixos.org/packages?show=xf86-video-chips&sort=relevance&query=xf86-video-chips)
- [cirrus aka `pkgs.xf86-video-cirrus`](https://search.nixos.org/packages?show=xf86-video-cirrus&sort=relevance&query=xf86-video-cirrus)
- [dummy aka `pkgs.xf86-video-dummy`](https://search.nixos.org/packages?show=xf86-video-dummy&sort=relevance&query=xf86-video-dummy)
- [fbdev aka `pkgs.xf86-video-fbdev`](https://search.nixos.org/packages?show=xf86-video-fbdev&sort=relevance&query=xf86-video-fbdev)
- [geode aka `pkgs.xf86-video-geode`](https://search.nixos.org/packages?show=xf86-video-geode&sort=relevance&query=xf86-video-geode)
- [i128 aka `pkgs.xf86-video-i128`](https://search.nixos.org/packages?show=xf86-video-i128&sort=relevance&query=xf86-video-i128)
- [i740 aka `pkgs.xf86-video-i740`](https://search.nixos.org/packages?show=xf86-video-i740&sort=relevance&query=xf86-video-i740)
- [intel aka `pkgs.xf86-video-intel`](https://search.nixos.org/packages?show=xf86-video-intel&sort=relevance&query=xf86-video-intel)
- [mga aka `pkgs.xf86-video-mga`](https://search.nixos.org/packages?show=xf86-video-mga&sort=relevance&query=xf86-video-mga)
- [neomagic aka `pkgs.xf86-video-neomagic`](https://search.nixos.org/packages?show=xf86-video-neomagic&sort=relevance&query=xf86-video-neomagic)
- [nested aka `pkgs.xf86-video-nested`](https://search.nixos.org/packages?show=xf86-video-nested&sort=relevance&query=xf86-video-nested)
- [nouveau aka `pkgs.xf86-video-nouveau`](https://search.nixos.org/packages?show=xf86-video-nouveau&sort=relevance&query=xf86-video-nouveau)
- [nv aka `pkgs.xf86-video-nv`](https://search.nixos.org/packages?show=xf86-video-nv&sort=relevance&query=xf86-video-nv)
- [omap aka `pkgs.xf86-video-omap`](https://search.nixos.org/packages?show=xf86-video-omap&sort=relevance&query=xf86-video-omap)
- [openchrome aka `pkgs.xf86-video-openchrome`](https://search.nixos.org/packages?show=xf86-video-openchrome&sort=relevance&query=xf86-video-openchrome)
- [qxl aka `pkgs.xf86-video-qxl`](https://search.nixos.org/packages?show=xf86-video-qxl&sort=relevance&query=xf86-video-qxl)
- [r128 aka `pkgs.xf86-video-r128`](https://search.nixos.org/packages?show=xf86-video-r128&sort=relevance&query=xf86-video-r128)
- [s3virge aka `pkgs.xf86-video-s3virge`](https://search.nixos.org/packages?show=xf86-video-s3virge&sort=relevance&query=xf86-video-s3virge)
- [savage aka `pkgs.xf86-video-savage`](https://search.nixos.org/packages?show=xf86-video-savage&sort=relevance&query=xf86-video-savage)
- [siliconmotion aka `pkgs.xf86-video-siliconmotion`](https://search.nixos.org/packages?show=xf86-video-siliconmotion&sort=relevance&query=xf86-video-siliconmotion)
- [sis aka `pkgs.xf86-video-sis`](https://search.nixos.org/packages?show=xf86-video-sis&sort=relevance&query=xf86-video-sis)
- [sisusb aka `pkgs.xf86-video-sisusb`](https://search.nixos.org/packages?show=xf86-video-sisusb&sort=relevance&query=xf86-video-sisusb)
- [suncg6 aka `pkgs.xf86-video-suncg6`](https://search.nixos.org/packages?show=xf86-video-suncg6&sort=relevance&query=xf86-video-suncg6)
- [sunffb aka `pkgs.xf86-video-sunffb`](https://search.nixos.org/packages?show=xf86-video-sunffb&sort=relevance&query=xf86-video-sunffb)
- [sunleo aka `pkgs.xf86-video-sunleo`](https://search.nixos.org/packages?show=xf86-video-sunleo&sort=relevance&query=xf86-video-sunleo)
- [tdfx aka `pkgs.xf86-video-tdfx`](https://search.nixos.org/packages?show=xf86-video-tdfx&sort=relevance&query=xf86-video-tdfx)
- [trident aka `pkgs.xf86-video-trident`](https://search.nixos.org/packages?show=xf86-video-trident&sort=relevance&query=xf86-video-trident)
- [v4l aka `pkgs.xf86-video-v4l`](https://search.nixos.org/packages?show=xf86-video-v4l&sort=relevance&query=xf86-video-v4l)
- [vbox aka `pkgs.xf86-video-vbox`](https://search.nixos.org/packages?show=xf86-video-vbox&sort=relevance&query=xf86-video-vbox)
- [vesa aka `pkgs.xf86-video-vesa`](https://search.nixos.org/packages?show=xf86-video-vesa&sort=relevance&query=xf86-video-vesa)
- [vmware aka `pkgs.xf86-video-vmware`](https://search.nixos.org/packages?show=xf86-video-vmware&sort=relevance&query=xf86-video-vmware)
- [voodoo aka `pkgs.xf86-video-voodoo`](https://search.nixos.org/packages?show=xf86-video-voodoo&sort=relevance&query=xf86-video-voodoo)

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.virtualScreen`

Virtual screen size for Xrandr.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  x = 2048;
  y = 2048;
}
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.wacom.enable`

Whether to enable the Wacom touchscreen/digitizer/tablet. If you ever have any issues such as, try switching to terminal (ctrl-alt-F1) and back which will make Xorg reconfigure the device ?

If you're not satisfied by the default behaviour you can override `environment.etc."X11/xorg.conf.d/70-wacom.conf"` in configuration.nix easily.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/hardware/wacom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/hardware/wacom.nix)

## `services.xserver.xautolock.enable`

Whether to enable xautolock.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.enableNotifier`

Whether to enable the notifier feature of xautolock. This publishes a notification before the autolock.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.extraOptions`

Additional command-line arguments to pass to `xautolock`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-detectsleep"
]
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.killer`

The script to use when nothing has happened for as long as `killtime`

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/current-system/systemd/bin/systemctl suspend"
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.killtime`

Minutes xautolock waits until it executes the script specified in `killer` (Has to be at least 10 minutes)

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.locker`

The script to use when automatically locking the computer.

**Type:** `string`

**Default:**

```nix
"${pkgs.xlockmore}/bin/xlock"
```

**Example:**

```nix
"${pkgs.i3lock}/bin/i3lock -i /path/to/img"
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.notifier`

Notification script to be used to warn about the pending autolock.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.libnotify}/bin/notify-send 'Locking in 10 seconds'"
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.notify`

Time (in seconds) before the actual lock when the notification about the pending lock should be published.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.nowlocker`

The script to use when manually locking the computer with `xautolock -locknow`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.i3lock}/bin/i3lock -i /path/to/img"
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xautolock.time`

Idle time (in minutes) to wait until xautolock locks the computer.

**Type:** `signed integer`

**Default:**

```nix
15
```

**Declared in:** [nixos/modules/services/x11/xautolock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xautolock.nix)

## `services.xserver.xkb.dir`

Path used for -xkbdir xserver parameter.

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.xkeyboard_config}/etc/X11/xkb"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xkb.extraLayouts`

Extra custom layouts that will be included in the xkb configuration. Information on how to create a new layout can be found here: <https://www.x.org/releases/current/doc/xorg-docs/input/XKB-Enhancing.html#Defining_New_Layouts>. For more examples see <https://wiki.archlinux.org/index.php/X_KeyBoard_extension#Basic_examples>

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mine = {
    description = "My custom xkb layout.";
    languages = [ "eng" ];
    symbolsFile = /path/to/my/layout;
  };
}
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.compatFile`

The path to the xkb compat file. This file sets the compatibility state, used to preserve compatibility with xkb-unaware programs. It must contain a `xkb_compat "name" { ... }` block.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.description`

A short description of the layout.

**Type:** `string`

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.geometryFile`

The path to the xkb geometry file. This (completely optional) file describes the physical layout of keyboard, which maybe be used by programs to depict it. It must contain a `xkb_geometry "name" { ... }` block.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.keycodesFile`

The path to the xkb keycodes file. This file specifies the range and the interpretation of the raw keycodes sent by the keyboard. It must contain a `xkb_keycodes "name" { ... }` block.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.languages`

A list of languages provided by the layout. (Use ISO 639-2 codes, for example: "eng" for english)

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.symbolsFile`

The path to the xkb symbols file. This is the most important file: it defines which symbol or action maps to each key and must contain a `xkb_symbols "name" { ... }` block.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.extraLayouts.<name>.typesFile`

The path to the xkb types file. This file specifies the key types that can be associated with the various keyboard keys. It must contain a `xkb_types "name" { ... }` block.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/x11/extra-layouts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/extra-layouts.nix)

## `services.xserver.xkb.layout`

X keyboard layout, or multiple keyboard layouts separated by commas.

**Type:** `string`

**Default:**

```nix
"us"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xkb.model`

X keyboard model.

**Type:** `string`

**Default:**

```nix
"pc104"
```

**Example:**

```nix
"presario"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xkb.options`

X keyboard options; layout switching goes here.

**Type:** `strings concatenated with ","`

**Default:**

```nix
"terminate:ctrl_alt_bksp"
```

**Example:**

```nix
"grp:caps_toggle,grp_led:scroll"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xkb.variant`

X keyboard variant.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"colemak"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xrandrHeads`

Multiple monitor configuration, just specify a list of XRandR outputs. The individual elements should be either simple strings or an attribute set of output options.

If the element is a string, it is denoting the physical output for a monitor, if it's an attribute set, you must at least provide the `output` option.

The monitors will be mapped from left to right in the order of the list.

By default, the first monitor will be set as the primary monitor if none of the elements contain an option that has set `primary` to `true`.

> **Note:** Only one monitor is allowed to be primary.

Be careful using this option with multiple graphic adapters or with drivers that have poor support for XRandR, unexpected things might happen with those.

**Type:** `list of ((submodule) or string convertible to it)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "HDMI-0"
  {
    output = "DVI-0";
    primary = true;
  }
  {
    monitorConfig = "Option \"Rotate\" \"left\"";
    output = "DVI-1";
  }
]
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xrandrHeads.*.monitorConfig`

Extra lines to append to the `Monitor` section verbatim. Available options are documented in the MONITOR section in `xorg.conf(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  DisplaySize 408 306
  Option "DPMS" "false"
''
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xrandrHeads.*.output`

The output name of the monitor, as shown by `xrandr(1)` invoked without arguments.

**Type:** `string`

**Example:**

```nix
"DVI-0"
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)

## `services.xserver.xrandrHeads.*.primary`

Whether this head is treated as the primary monitor,

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/xserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xserver.nix)
