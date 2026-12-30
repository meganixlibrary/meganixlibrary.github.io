---
title: "services.displayManager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.displayManager"
license: "MIT"
options: 88
---

# services.displayManager

## `services.displayManager.enable`

Whether to enable shared display manager integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.airlock.enable`

Whether to enable Airlock, a clean and modern Material Design 3 Quickshell greeter for greetd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/airlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/airlock.nix)

## `services.displayManager.airlock.package`

The airlock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.airlock
```

**Declared in:** [nixos/modules/services/display-managers/airlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/airlock.nix)

## `services.displayManager.airlock.compositor.package`

The cage package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cage
```

**Declared in:** [nixos/modules/services/display-managers/airlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/airlock.nix)

## `services.displayManager.airlock.compositor.extraArgs`

Arguments to pass to the compositor (defaults to cage).

**Type:** `list of string`

**Default:**

```nix
[
  "-s"
]
```

**Example:**

```nix
[
  "-s"
  "-m"
  "last"
]
```

**Declared in:** [nixos/modules/services/display-managers/airlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/airlock.nix)

## `services.displayManager.airlock.extraArgs`

Extra command-line arguments to pass to `astra-airlock` (e.g. display output options).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--only"
  "DP-1"
]
```

**Declared in:** [nixos/modules/services/display-managers/airlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/airlock.nix)

## `services.displayManager.airlock.syncDynamicScheme.enable`

Whether to enable sudoers permissions for wheel users to sync active desktop themes to the greeter non-interactively.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/airlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/airlock.nix)

## `services.displayManager.autoLogin`

Auto login configuration attrset.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.autoLogin.enable`

Automatically log in as [`services.displayManager.autoLogin.user`](#servicesdisplaymanagerautologinuser).

**Type:** `boolean`

**Default:**

```nix
config.services.displayManager.autoLogin.user != null
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.autoLogin.user`

User to be used for the automatic login.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.cosmic-greeter.enable`

Whether to enable COSMIC greeter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/cosmic-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/cosmic-greeter.nix)

## `services.displayManager.cosmic-greeter.package`

The cosmic-greeter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cosmic-greeter
```

**Declared in:** [nixos/modules/services/display-managers/cosmic-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/cosmic-greeter.nix)

## `services.displayManager.defaultSession`

Graphical session to pre-select in the session chooser (only effective for GDM, LightDM and SDDM).

On GDM, LightDM and SDDM, it will also be used as a session for auto-login.

Set this option to empty string to get an error with a list of currently available sessions.

**Type:** `null or session name`

**Default:**

```nix
null
```

**Example:**

```nix
"gnome"
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.dux-greeter.enable`

Whether to enable Dux Greeter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.package`

The dux-greeter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dux-greeter
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.compositor.customConfig`

Custom compositor configuration to use for the greeter session.

This configuration is written to a file and passed to the compositor when launching the greeter. The format and available options depend on the selected compositor.

Leave empty to use the system's default compositor configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # Niri example
  input {
      keyboard {
          xkb {
              layout "us"
          }
      }
  }
''
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.compositor.name`

The Wayland compositor to run the greeter in.

The specified compositor must be enabled via its corresponding `programs.<compositor>.enable` option.

Supported compositors:

- niri: A scrollable-tiling Wayland compositor
- hyprland: A dynamic tiling Wayland compositor
- sway: An i3-compatible Wayland compositor
- mango: A dwm-inspired Wayland compositor with modern config options and multiple layouts
- miracle-wm: A keyboard-driven Wayland compositor with smooth animations and extensibility
- labwc: Lightweight stacking Wayland compositor inspired by Openbox

**Type:** `one of "niri", "hyprland", "sway", "mangowc", "miracle-wm", "labwc"`

**Example:**

```nix
"niri"
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.configFiles`

List of Dux Shell configuration files to copy into the greeter data directory at `/var/lib/dms-greeter`.

This is useful for preserving user preferences like wallpapers, themes, and other settings in the greeter screen.

> **Tip:** Use `configHome` instead if your configuration files are in standard XDG locations.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/home/user/.config/dms/settings.json"
  "/home/user/.local/state/dms/session.json"
]
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.configHome`

Path to a user's home directory from which to copy Dux Shell configuration files.

When set, the following files will be automatically copied to the greeter:

- `~/.config/dms/settings.json`
- `~/.local/state/dms/session.json`
- `~/.cache/dms/dms-colors.json`

Legacy files from the deprecated `DankMaterialShell` directories are also copied, with files from the current `dms` directories taking precedence.

If your configuration files are in non-standard locations, use the `configFiles` option instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/home/alice"
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.logs.path`

File path where Dux Greeter logs will be saved.

This is useful for debugging greeter issues. Logs will include output from both the greeter and the compositor.

**Type:** `absolute path`

**Default:**

```nix
"/tmp/dms-greeter.log"
```

**Example:**

```nix
"/var/log/dms-greeter.log"
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.logs.save`

Whether to enable saving logs from Dux Greeter to a file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.dux-greeter.quickshell.package`

The Quickshell package to use for the greeter.

Defaults to the quickshell package from `programs.dux-shell` if it is enabled, otherwise defaults to `pkgs.quickshell`.

**Type:** `package`

**Default:**

```nix
if config.programs.dux-shell.enable
then config.programs.dux-shell.quickshell.package
else pkgs.quickshell;
```

**Declared in:** [nixos/modules/services/display-managers/dux-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/dux-greeter.nix)

## `services.displayManager.gdm.enable`

Whether to enable GDM, the GNOME Display Manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.gdm.autoLogin.delay`

Seconds of inactivity after which the autologin will be performed.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.gdm.autoSuspend`

On the GNOME Display Manager login screen, suspend the machine after inactivity. (Does not affect automatic suspend while logged in, or at lock screen.)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.gdm.banner`

Optional message to display on the login screen.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  foo
  bar
  baz
''
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.gdm.debug`

Whether to enable debugging messages in GDM.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.gdm.extraPackages`

Additional packages to add to XDG_DATA_DIRS for GDM. The `/share` directory of each package will be added to the data path.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.gnome-themes-extra ]
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.gdm.settings`

Options passed to the gdm daemon. See [here](https://help.gnome.org/admin/gdm/stable/configuration.html.en#daemonconfig) for supported options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  debug = {
    enable = true;
  };
}
```

**Declared in:** [nixos/modules/services/display-managers/gdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/gdm.nix)

## `services.displayManager.generic.enable`

Whether to enable generic display manager integration - deprecated.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/generic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/generic.nix)

## `services.displayManager.generic.environment`

Additional environment variables needed by the display manager.

**Type:** `attribute set of unspecified value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/display-managers/generic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/generic.nix)

## `services.displayManager.generic.execCmd`

Command to start the display manager.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.lightdm}/bin/lightdm"
```

**Declared in:** [nixos/modules/services/display-managers/generic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/generic.nix)

## `services.displayManager.generic.preStart`

Script executed before the display manager is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"rm -f /var/log/my-display-manager.log"
```

**Declared in:** [nixos/modules/services/display-managers/generic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/generic.nix)

## `services.displayManager.hiddenUsers`

A list of users which will not be shown in the display manager.

**Type:** `list of string`

**Default:**

```nix
[
  "nobody"
]
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.lemurs.enable`

Whether to enable lemurs, a customizable TUI display/login manager.

> **Note:** For Wayland compositors, your user must be in the "seat" group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/lemurs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/lemurs.nix)

## `services.displayManager.lemurs.package`

The lemurs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lemurs
```

**Declared in:** [nixos/modules/services/display-managers/lemurs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/lemurs.nix)

## `services.displayManager.lemurs.settings`

Configuration for lemurs, provided as a Nix attribute set and automatically serialized to TOML. See [lemurs configuration documentation](https://github.com/coastalwhite/lemurs/blob/main/extra/config.toml) for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  do_log = true;
}
```

**Declared in:** [nixos/modules/services/display-managers/lemurs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/lemurs.nix)

## `services.displayManager.logToFile`

Whether the display manager redirects the output of the session script to `~/.xsession-errors`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.logToJournal`

Whether the display manager redirects the output of the session script to the systemd journal.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)

## `services.displayManager.ly.enable`

Whether to enable ly as the display manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/ly.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/ly.nix)

## `services.displayManager.ly.package`

The ly package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ly
```

**Declared in:** [nixos/modules/services/display-managers/ly.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/ly.nix)

## `services.displayManager.ly.settings`

Extra settings merged in and overwriting defaults in config.ini.

**Type:** `attribute set of (INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  load = false;
  save = false;
}
```

**Declared in:** [nixos/modules/services/display-managers/ly.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/ly.nix)

## `services.displayManager.ly.x11Support`

Whether to enable support for X11

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/ly.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/ly.nix)

## `services.displayManager.noctalia-greeter.enable`

Whether to enable Noctalia Greeter, a minimal login greeter for greetd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.noctalia-greeter.package`

The noctalia-greeter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.noctalia-greeter
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.noctalia-greeter.cursorTheme.package`

The cursor theme package to use.

**Type:** `null or package`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.noctalia-greeter.cursorTheme.name`

Name of the cursor theme to use for noctalia-greeter.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.noctalia-greeter.extraArgs`

Arguments to add to the noctalia-greeter-session invocation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.noctalia-greeter.passwordlessSyncUsers`

Local users allowed to apply the constrained appearance-only sync through Polkit without authentication. The constrained sync operation never accepts session command configuration. Leave empty to require administrator authentication for every sync.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice"
]
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.noctalia-greeter.settings`

Settings for noctalia-greeter written to greeter.toml.

Note that it also can contain some state, like the most recently used session, which will be clobbered on every activation and boot. This is due to an upstream limitation; the state is due to be moved to another file.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cursor = {
    size = 24;
    theme = "Adwaita";
  };
  keyboard = {
    layout = "us";
  };
}
```

**Declared in:** [nixos/modules/services/display-managers/noctalia-greeter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/noctalia-greeter.nix)

## `services.displayManager.phrog.enable`

Whether to enable phrog, a touch-friendly greetd greeter built on Phosh. Configures greetd to run it under phoc, replacing the display manager .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.phrog.package`

The phrog package to use.

**Type:** `package`

**Default:**

```nix
pkgs.phrog
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.phrog.home`

Home directory for greetd's `greeter` user. phrog persists its `last-user` and `last-session` settings through dconf, which needs a writable home; the default `greeter` account has none.

**Type:** `absolute path`

**Default:**

```nix
"/run/phrog"
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.phrog.osk.enable`

Whether to enable Start an on-screen keyboard next to the greeter. Without it there is no way to type a password on a device with no hardware keyboard. .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.phrog.osk.package`

Package providing the OSK binary.

**Type:** `package`

**Default:**

```nix
pkgs.squeekboard
```

**Example:**

```nix
"pkgs.stevia"
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.phrog.phocConfig`

Config rendered to the `phoc.ini` the greeter's compositor is started with. The default sets suitable scale for a phone and assumes output is DSI-1

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{
  core = {
    xwayland = false;
  };
  "output:DSI-1" = {
    scale = 2;
  };
}
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.phrog.phocPackage`

The phoc compositor the greeter runs under.

**Type:** `package`

**Default:**

```nix
pkgs.phoc
```

**Declared in:** [nixos/modules/services/display-managers/phrog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/phrog.nix)

## `services.displayManager.plasma-login-manager.enable`

Whether to enable Plasma Login Manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/plasma-login-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/plasma-login-manager.nix)

## `services.displayManager.plasma-login-manager.package`

The plasma-login-manager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.plasma-login-manager
```

**Declared in:** [nixos/modules/services/display-managers/plasma-login-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/plasma-login-manager.nix)

## `services.displayManager.plasma-login-manager.settings`

Additional settings for Plasma Login Manager (see `man plasmalogin.conf`)

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Users = {
    ReuseSession = false;
  };
}
```

**Declared in:** [nixos/modules/services/display-managers/plasma-login-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/plasma-login-manager.nix)

## `services.displayManager.regreet.enable`

Enable ReGreet, a clean and customizable greeter for greetd.

By default enables `services.greetd` and configures a `default_session` to launch ReGreet using the `cage` compositor.

See the [ReGreet Readme](https://github.com/rharish101/ReGreet#set-as-default-session) for other examples.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.package`

The regreet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.regreet
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.cageArgs`

Arguments to be passed to [cage](https://github.com/cage-kiosk/cage) when using it as the default compositor.

**Type:** `list of string`

**Default:**

```nix
[
  "-s"
  "-d"
]
```

**Example:**

```nix
[ "-s" "-d" "-m" "last" ]
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.cursorTheme.package`

The package that provides the cursor theme given in the name option.

**Type:** `package`

**Default:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.cursorTheme.name`

Name of the cursor theme to use for regreet.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.extraCss`

Extra CSS rules to apply on top of the GTK theme. Refer to [GTK CSS Properties](https://docs.gtk.org/gtk4/css-properties.html) for modifiable properties.

**Type:** `absolute path or strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.font.package`

The package that provides the font given in the name option.

**Type:** `package`

**Default:**

```nix
pkgs.cantarell-fonts
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.font.name`

Name of the font to use for regreet.

**Type:** `string`

**Default:**

```nix
"Cantarell"
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.font.size`

Size of the font to use for regreet.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
16
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.iconTheme.package`

The package that provides the icon theme given in the name option.

**Type:** `package`

**Default:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.iconTheme.name`

Name of the icon theme to use for regreet.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.settings`

ReGreet configuration file. Refer <https://github.com/rharish101/ReGreet/blob/main/regreet.sample.toml> for options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.theme.package`

The package that provides the theme given in the name option. Not needed for `Adwaita`, `Adwaita-dark`, `HighContrast` and `HighContrastInverse`, which GTK4 provides itself.

**Type:** `null or package`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.regreet.theme.name`

Name of the theme to use for regreet.

**Type:** `string`

**Default:**

```nix
"Adwaita"
```

**Declared in:** [nixos/modules/services/display-managers/regreet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/regreet.nix)

## `services.displayManager.sddm.enable`

Whether to enable sddm as the display manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.enableHidpi`

Whether to enable automatic HiDPI mode.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.package`

The sddm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.sddm
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.autoLogin.minimumUid`

Minimum user ID for auto-login user.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.autoLogin.relogin`

If true automatic login will kick in again on session exit (logout), otherwise it will only log in automatically when the display-manager is started.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.autoNumlock`

Enable numlock at login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.extraPackages`

Extra Qt plugins / QML libraries to add to the environment.

**Type:** `list of package`

**Default:**

```nix
"[]"
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.settings`

Extra settings merged in and overwriting defaults in sddm.conf.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Autologin = {
    Session = "plasma.desktop";
    User = "john";
  };
}
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.setupScript`

A script to execute when starting the display server. DEPRECATED, please use [`services.xserver.displayManager.setupCommands`](xserver/displayManager.md#servicesxserverdisplaymanagersetupcommands).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # workaround for using NVIDIA Optimus without Bumblebee
  xrandr --setprovideroutputsource modesetting NVIDIA-0
  xrandr --auto
''
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.stopScript`

A script to execute when stopping the display server.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.theme`

Greeter theme to use.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.where-is-my-sddm-theme.override { variants = [ "qt5" ]; }}/share/sddm/themes/where_is_my_sddm_theme_qt5"
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.wayland.enable`

Whether to enable experimental Wayland support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sddm.wayland.compositor`

The compositor to use: kwin, weston

**Type:** `one of "kwin", "weston"`

**Default:**

```nix
"weston"
```

**Declared in:** [nixos/modules/services/display-managers/sddm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/sddm.nix)

## `services.displayManager.sessionPackages`

A list of packages containing x11 or wayland session files to be passed to the display manager.

**Type:** `list of package with provided sessions`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/display-managers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/default.nix)
