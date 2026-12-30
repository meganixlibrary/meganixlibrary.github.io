---
title: "services.desktopManager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.desktopManager"
license: "MIT"
options: 36
---

# services.desktopManager

## `services.desktopManager.budgie.enable`

Whether to enable the Budgie desktop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/budgie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/budgie.nix)

## `services.desktopManager.budgie.extraGSettingsOverridePackages`

List of packages for which GSettings are overridden.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktop-managers/budgie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/budgie.nix)

## `services.desktopManager.budgie.extraGSettingsOverrides`

Additional GSettings overrides.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/desktop-managers/budgie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/budgie.nix)

## `services.desktopManager.budgie.extraPlugins`

Extra plugins for the Budgie desktop

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.budgie-analogue-clock-applet ]
```

**Declared in:** [nixos/modules/services/desktop-managers/budgie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/budgie.nix)

## `services.desktopManager.budgie.sessionPath`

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

**Declared in:** [nixos/modules/services/desktop-managers/budgie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/budgie.nix)

## `services.desktopManager.cosmic.enable`

Whether to enable COSMIC desktop environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/cosmic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/cosmic.nix)

## `services.desktopManager.cosmic.showExcludedPkgsWarning`

Whether to enable the warning for excluding core packages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/cosmic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/cosmic.nix)

## `services.desktopManager.cosmic.xwayland.enable`

Whether to enable Xwayland support for the COSMIC compositor.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/cosmic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/cosmic.nix)

## `services.desktopManager.gnome.enable`

Enable GNOME desktop manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.debug`

Whether to enable pkgs.gnome-session debug messages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.extraGSettingsOverridePackages`

List of packages for which gsettings are overridden.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.extraGSettingsOverrides`

Additional gsettings overrides.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.enableMetacity`

Whether to enable the standard GNOME Flashback session with Metacity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.customSessions`

Other GNOME Flashback sessions to enable.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.customSessions.*.enableGnomePanel`

Whether to enable the GNOME panel in this session.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.customSessions.*.wmCommand`

The executable of the window manager to use.

**Type:** `string`

**Example:**

```nix
"${pkgs.haskellPackages.xmonad}/bin/xmonad"
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.customSessions.*.wmLabel`

The name of the window manager to show in the session chooser.

**Type:** `string`

**Example:**

```nix
"XMonad"
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.customSessions.*.wmName`

A unique identifier for the window manager.

**Type:** `string matching the pattern [a-zA-Z0-9_-]+`

**Example:**

```nix
"xmonad"
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.flashback.panelModulePackages`

Packages containing modules that should be made available to `pkgs.gnome-panel` (usually for applets).

If you're packaging something to use here, please install the modules in `$out/lib/gnome-panel/modules`.

**Type:** `list of package`

**Default:**

```nix
[ pkgs.gnome-applets ]
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.gnome.sessionPath`

Additional list of packages to be added to the session search path. Useful for GNOME Shell extensions or GSettings-conditional autostart.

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

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.desktopManager.lomiri.enable`

Whether to enable the Lomiri graphical shell (formerly known as Unity8) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/lomiri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/lomiri.nix)

## `services.desktopManager.pantheon.enable`

Enable the pantheon desktop manager

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.pantheon.debug`

Whether to enable gnome-session debug messages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.pantheon.extraGSettingsOverridePackages`

List of packages for which gsettings are overridden.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.pantheon.extraGSettingsOverrides`

Additional gsettings overrides.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.pantheon.extraSwitchboardPlugs`

Plugs to add to Switchboard.

**Type:** `null or (list of package)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.pantheon.extraWingpanelIndicators`

Indicators to add to Wingpanel.

**Type:** `null or (list of package)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.pantheon.sessionPath`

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

**Declared in:** [nixos/modules/services/desktop-managers/pantheon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/pantheon.nix)

## `services.desktopManager.phosh.enable`

Enable the Phone Shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktop-managers/phosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/phosh.nix)

## `services.desktopManager.phosh.package`

The phosh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.phosh
```

**Declared in:** [nixos/modules/services/desktop-managers/phosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/phosh.nix)

## `services.desktopManager.phosh.group`

The group to run the Phosh service.

**Type:** `string`

**Example:**

```nix
"users"
```

**Declared in:** [nixos/modules/services/desktop-managers/phosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/phosh.nix)

## `services.desktopManager.phosh.phocConfig`

Configurations for the Phoc compositor.

**Type:** `strings concatenated with "\n" or absolute path or (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/desktop-managers/phosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/phosh.nix)

## `services.desktopManager.phosh.user`

The user to run the Phosh service.

**Type:** `string`

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/services/desktop-managers/phosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/phosh.nix)

## `services.desktopManager.plasma6.enable`

Enable the Plasma 6 (KDE 6) desktop environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktop-managers/plasma6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/plasma6.nix)

## `services.desktopManager.plasma6.enableQt5Integration`

Enable Qt 5 integration (theming, etc). Disable for a pure Qt 6 system.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/plasma6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/plasma6.nix)

## `services.desktopManager.plasma6.notoPackage`

The Noto fonts - used for UI by default package to use.

**Type:** `package`

**Default:**

```nix
pkgs.noto-fonts
```

**Example:**

```nix
noto-fonts-lgc-plus
```

**Declared in:** [nixos/modules/services/desktop-managers/plasma6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/plasma6.nix)
