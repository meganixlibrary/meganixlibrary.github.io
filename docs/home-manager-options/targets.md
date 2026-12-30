---
title: "targets"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/targets.html"
license: "MIT"
options: 84
---

# targets

## `targets.darwin.copyApps.enable`

Whether to enable copying macOS applications to the user environment (works with Spotlight).

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.hostPlatform.isDarwin && (lib.versionAtLeast config.home.stateVersion "25.11")
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/copyapps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/copyapps.nix)

## `targets.darwin.copyApps.enableChecks`

Whether to enable enable App Management checks.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/copyapps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/copyapps.nix)

## `targets.darwin.copyApps.directory`

Path to link apps relative to the home directory.

**Type:** `string`

**Default:**

```nix
"Applications/Home Manager Apps"
```

**Declared in:** [home-manager/modules/targets/darwin/copyapps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/copyapps.nix)

## `targets.darwin.currentHostDefaults`

Set macOS user defaults. Unlike [`targets.darwin.defaults`](#targetsdarwindefaults), the preferences will only be applied to the currently logged-in host. This distinction is important for networked accounts.

Values set to `null` are ignored.

> **Warning:** Some settings might require a re-login to take effect.

**Type:** `open submodule of attribute set of attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "com.apple.controlcenter" = {
    BatteryShowPercentage = true;
  };
}
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults)

## `targets.darwin.currentHostDefaults."com.apple.controlcenter".BatteryShowPercentage`

Whether to show battery percentage in the menu bar.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-currenthost.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-currenthost.nix)

## `targets.darwin.defaults`

Set macOS user defaults. Values set to `null` are ignored.

> **Warning:** Some settings might require a re-login to take effect.

> **Warning:** Some settings are only read from [`targets.darwin.currentHostDefaults`](#targetsdarwincurrenthostdefaults).

**Type:** `open submodule of attribute set of attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "com.apple.desktopservices" = {
    DSDontWriteNetworkStores = true;
    DSDontWriteUSBStores = true;
  };
}
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults)

## `targets.darwin.defaults.NSGlobalDomain.AppleLanguages`

Sets the language to use in the preferred order.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "en"
]
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.AppleLocale`

Configures the user locale.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"en_US"
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.AppleMeasurementUnits`

Sets the measurement unit.

**Type:** `null or one of "Centimeters", "Inches"`

**Default:**

```nix
null
```

**Example:**

```nix
"Centimeters"
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.AppleMetricUnits`

Whether to enable the metric system.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.ApplePressAndHoldEnabled`

Repeat a key when it is held down (false) or display the accented character selector (true)

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.AppleShowAllExtensions`

Always show file extensions in Finder

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.AppleTemperatureUnit`

Sets the temperature unit.

**Type:** `null or one of "Celsius", "Fahrenheit"`

**Default:**

```nix
null
```

**Example:**

```nix
"Celsius"
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.KeyRepeat`

Interval between key repetitions when holding down a key. Lower is faster. When setting through the control panel, 2 is the lowest value, and 120 the highest.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.NSAutomaticCapitalizationEnabled`

Whether to enable automatic capitalization.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.NSAutomaticDashSubstitutionEnabled`

Whether to enable smart dashes.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.NSAutomaticPeriodSubstitutionEnabled`

Whether to enable period with double space.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.NSAutomaticQuoteSubstitutionEnabled`

Whether to enable smart quotes.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults.NSGlobalDomain.NSAutomaticSpellingCorrectionEnabled`

Whether to enable spelling correction.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari".AutoFillCreditCardData`

Whether to enable autofill of credit card numbers.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari".AutoFillPasswords`

Whether to enable autofill of usernames and passwords.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari".AutoOpenSafeDownloads`

Whether to enable opening of downloaded files.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari".IncludeDevelopMenu`

Whether to enable "Develop" menu in the menu bar.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari".ShowOverlayStatusBar`

Whether to enable status bar.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari".WebKitDeveloperExtrasEnabledPreferenceKey`

Configures the web inspector.

> **Warning:** Instead of setting this option directly, set `IncludeDevelopMenu` instead.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari"."WebKitPreferences.developerExtrasEnabled"`

Configures the web inspector.

> **Warning:** Instead of setting this option directly, set `IncludeDevelopMenu` instead.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.Safari.SandboxBroker".ShowDevelopMenu`

Show the "Develop" menu in Safari's menubar.

> **Warning:** Instead of setting this option directly, set `"com.apple.Safari".IncludeDevelopMenu` instead.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.desktopservices".DSDontWriteNetworkStores`

Disable use of `.DS_Store` files on network shares. See [the official article](https://support.apple.com/en-us/HT208209) for more info.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.desktopservices".DSDontWriteUSBStores`

Disable use of `.DS_Store` files on thumb drives.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".autohide`

Hide the Dock automatically

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".expose-group-apps`

Whether to enable grouping of windows by application in Mission Control.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".orientation`

Position of the Dock on the screen

**Type:** `null or one of "left", "bottom", "right"`

**Default:**

```nix
null
```

**Example:**

```nix
"left"
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-apps`

Persistent applications, spacers, files, and folders in the Dock. Strings and paths are shorthand for applications. Native Dock tile dictionaries are passed through unchanged and can be mixed with shorthand entries.

Set to `null` to leave the setting unchanged or `[ ]` to clear it. Restart the Dock or log out and back in for changes to take effect.

**Type:** `null or (list of (((attribute set of anything) or attribute-tagged union with choices: app, file, folder, spacer) or (string or absolute path) convertible to it))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-apps.*.app`

An application to be added to the dock.

**Type:** `string`

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-apps.*.file`

A file to be added to the dock.

**Type:** `string`

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-apps.*.folder`

A folder to be added to the dock.

**Type:** `string`

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-apps.*.spacer`

A spacer to be added to the dock. Can be small or regular size.

**Type:** `submodule`

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-apps.*.spacer.small`

Whether the spacer is small.

**Type:** `boolean`

**Default:**

```nix
false
```

## `targets.darwin.defaults."com.apple.dock".persistent-others`

Persistent files and folders in the Dock. Strings and paths are shorthand for folders. Native Dock tile dictionaries are passed through unchanged and can be mixed with shorthand entries.

Set to `null` to leave the setting unchanged or `[ ]` to clear it. Restart the Dock or log out and back in for changes to take effect.

**Type:** `null or (list of (((attribute set of anything) or attribute-tagged union with choices: file, folder) or (string or absolute path) convertible to it))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-others.*.file`

A file to be added to the dock.

**Type:** `string`

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-others.*.folder`

A folder to be added to the dock.

**Type:** `(submodule) or string convertible to it`

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".persistent-others.*.folder.arrangement`

Sort order for files in folder when clicked.

**Type:** `one of "name", "date-added", "date-modified", "date-created", "kind"`

**Default:**

```nix
"name"
```

## `targets.darwin.defaults."com.apple.dock".persistent-others.*.folder.displayas`

How to display the folder before clicked. stack: Stack of file previews. folder: A folder icon

**Type:** `one of "stack", "folder"`

**Default:**

```nix
"stack"
```

## `targets.darwin.defaults."com.apple.dock".persistent-others.*.folder.path`

Path to a folder to be added to the dock.

**Type:** `string`

## `targets.darwin.defaults."com.apple.dock".persistent-others.*.folder.showas`

Effect to show files when clicked. fan: fan-out effect, grid: box, list: list

**Type:** `one of "automatic", "fan", "grid", "list"`

**Default:**

```nix
"automatic"
```

## `targets.darwin.defaults."com.apple.dock".size-immutable`

Whether to enable locking of the dock size.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.dock".tilesize`

Sets the size of the dock.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
64
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.finder".AppleShowAllFiles`

Show hidden files in Finder

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.finder".FXRemoveOldTrashItems`

Automatically delete items from trash after 30 days

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.finder".ShowPathBar`

Show the path bar at the bottom of a Finder window

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.finder".ShowStatusBar`

Show the status bar at the bottom of a Finder window

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.battery".ShowPercent`

This option no longer works on macOS 11 and later. Instead, use `targets.darwin.currentHostDefaults.\"com.apple.controlcenter\".BatteryShowPercentage`.

Whether to show battery percentage in the menu bar.

**Type:** `null or one of "YES", "NO"`

**Default:**

```nix
null
```

**Example:**

```nix
"NO"
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".IsAnalog`

Whether to enable showing an analog clock instead of a digital one.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".Show24Hour`

Whether to enable showing a 24-hour clock, instead of a 12-hour clock.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".ShowAMPM`

Show the AM/PM label. Useful if Show24Hour is false. Default is null.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".ShowDate`

Show the full date. Default is null.

0 = When Space Allows 1 = Always 2 = Never

**Type:** `null or one of 0, 1, 2`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".ShowDayOfMonth`

Whether to enable showing the day of the month.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".ShowDayOfWeek`

Whether to enable showing the day of the week.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.apple.menuextra.clock".ShowSeconds`

Whether to enable showing the clock with second precision, instead of minutes.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.googlecode.iterm2".AddNewTabAtEndOfTabs`

Whether to enable placement of new tabs at the end of the tab bar.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.googlecode.iterm2".AlternateMouseScroll`

Whether to enable arrow keys when scrolling in alternate screen mode.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.googlecode.iterm2".CopySelection`

Whether to enable copy to clipboard upon selecting text.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.googlecode.iterm2".ExperimentalKeyHandling`

Whether to enable experimental key handling for AquaSKK compatibility.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.defaults."com.googlecode.iterm2".OpenTmuxWindowsIn`

Configures how to restore tmux windows when attaching to a session.

**Possible Values**

- `0`

  Native windows

- `1`

  Native tabs in a new window

- `2`

  Tabs in the attaching window

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2
```

**Declared in:** [home-manager/modules/targets/darwin/user-defaults/opts-allhosts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/user-defaults/opts-allhosts.nix)

## `targets.darwin.keybindings`

This will configure the default keybindings for text fields in macOS applications. See [Apple's documentation](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/EventOverview/TextDefaultsBindings/TextDefaultsBindings.html) for more details.

> **Warning:** Existing keybinding configuration will be wiped when using this option.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "^u" = "deleteToBeginningOfLine:";
  "^w" = "deleteWordBackward:";
}
```

**Declared in:** [home-manager/modules/targets/darwin/keybindings.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/keybindings.nix)

## `targets.darwin.linkApps.enable`

Whether to enable linking macOS applications to the user environment.

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.hostPlatform.isDarwin && (lib.versionOlder config.home.stateVersion "25.11")
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/darwin/linkapps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/linkapps.nix)

## `targets.darwin.linkApps.directory`

Path to link apps relative to the home directory.

**Type:** `string`

**Default:**

```nix
"Applications/Home Manager Apps"
```

**Declared in:** [home-manager/modules/targets/darwin/linkapps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/linkapps.nix)

## `targets.darwin.search`

Default search engine.

**Type:** `null or one of "Bing", "DuckDuckGo", "Ecosia", "Google", "Yahoo"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/targets/darwin/search.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/darwin/search.nix)

## `targets.genericLinux.enable`

Whether to enable settings that make Home Manager work better on GNU/Linux distributions other than NixOS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/generic-linux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux.nix)

## `targets.genericLinux.gpu.enable`

Whether to enable GPU driver integration for non-NixOS systems.

**Type:** `boolean`

**Default:**

```nix
config.targets.genericLinux.enable && config.targets.genericLinux.nixGL.packages == null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.gpu.packages`

The Nixpkgs package set where drivers are taken from.

**Type:** `attribute set`

**Default:**

```nix
pkgs
```

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.gpu.nixStateDirectory`

The path to the Nix state directory. This only needs to be changed from default if the path was overridden, e.g., by setting the `NIX_STATE_DIR` environment variable.

**Type:** `absolute path`

**Default:**

```nix
"/nix/var/nix"
```

**Example:**

```nix
"/var/lib/nix"
```

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.gpu.nvidia.enable`

Whether to enable proprietary Nvidia drivers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.gpu.nvidia.sha256`

The hash of the downloaded driver file. It can be obtained by running, for example,

```sh
nix store prefetch-file https://download.nvidia.com/XFree86/Linux-x86_64/@VERSION@/NVIDIA-Linux-x86_64-@VERSION@.run
```

where `@VERSION@` is replaced with the exact driver version. If you are on ARM, replace Linux-x86_64 with Linux-aarch64.

**Type:** `null or string matching the pattern sha256-.*=`

**Default:**

```nix
null
```

**Example:**

```nix
"sha256-hfK1D5EiYcGRegss9+H5dDr/0Aj9wPIJ9NVWP3dNUC0="
```

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.gpu.nvidia.version`

The exact version of Nvidia drivers to use. This version **must** match the version of the driver used by the host OS.

**Type:** `null or string matching the pattern [0-9]{3}\.[0-9]{2,3}(\.[0-9]{2,3})?`

**Default:**

```nix
null
```

**Example:**

```nix
"550.163.01"
```

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.gpu.setupPackage`

Resulting setup package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/targets/generic-linux/gpu](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/gpu)

## `targets.genericLinux.nixGL.packages`

The nixGL package set containing GPU library wrappers. This can be used to provide OpenGL and Vulkan access to applications on non-NixOS systems by using `(config.lib.nixGL.wrap <package>)` for the default wrapper, or `(config.lib.nixGL.wrappers.<wrapper> <package>)` for any available wrapper.

The wrapper functions are always available. If this option is empty (the default), they are a no-op. This is useful on NixOS where the wrappers are unnecessary.

Note that using any Nvidia wrapper requires building the configuration with the `--impure` option.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
inputs.nixGL.packages
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.defaultWrapper`

The package wrapper function available for use as `(config.lib.nixGL.wrap \<package>)`. Intended to start programs on the main GPU.

Wrapper functions can be found under `config.lib.nixGL.wrappers`. They can be used directly, however, setting this option provides a convenient shorthand.

The following wrappers are available:

- mesa
- mesaPrime
- nvidia
- nvidiaPrime

**Type:** `one of "mesa", "mesaPrime", "nvidia", "nvidiaPrime"`

**Default:**

```nix
"mesa"
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.installScripts`

For each wrapper `wrp` named in the provided list, a wrapper script named `nixGLWrp` is installed into the environment. These scripts are useful for running programs not installed via Home Manager.

The following wrappers are available:

- mesa
- mesaPrime
- nvidia
- nvidiaPrime

**Type:** `null or (list of (one of "mesa", "mesaPrime", "nvidia", "nvidiaPrime"))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "mesa"
  "mesaPrime"
]
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.offloadWrapper`

The package wrapper function available for use as `(config.lib.nixGL.wrapOffload <package>)`. Intended to start programs on the secondary GPU.

Wrapper functions can be found under `config.lib.nixGL.wrappers`. They can be used directly, however, setting this option provides a convenient shorthand.

The following wrappers are available:

- mesa
- mesaPrime
- nvidia
- nvidiaPrime

**Type:** `one of "mesa", "mesaPrime", "nvidia", "nvidiaPrime"`

**Default:**

```nix
"mesaPrime"
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.prime.card`

Selects the non-default graphics card used for PRIME render offloading. The value can be:

- a number, selecting the n-th non-default GPU;
- a PCI bus id in the form `pci-XXX_YY_ZZ_U`;
- a PCI id in the form `vendor_id:device_id`

For more information, consult the Mesa documentation on the `DRI_PRIME` environment variable.

**Type:** `string`

**Default:**

```nix
"1"
```

**Example:**

```nix
"pci-0000_06_00_0"
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.prime.installScript`

If this option is set, the wrapper script `prime-offload` is installed into the environment. It allows starting programs on the secondary GPU selected by the [`targets.genericLinux.nixGL.prime.card`](#targetsgenericlinuxnixglprimecard) option. This makes sense when the program is not already using one of nixGL PRIME wrappers, or for programs not installed from Nixpkgs.

This option can be set to either "mesa" or "nvidia", making the script use one or the other graphics library.

**Type:** `null or one of "mesa", "nvidia"`

**Default:**

```nix
null
```

**Example:**

```nix
"mesa"
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.prime.nvidiaProvider`

If this option is set, it overrides the offload provider for Nvidia PRIME offloading. Consult the proprietary Nvidia driver documentation on the `__NV_PRIME_RENDER_OFFLOAD_PROVIDER` environment variable.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"NVIDIA-G0"
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)

## `targets.genericLinux.nixGL.vulkan.enable`

Whether to enable Vulkan in nixGL wrappers.

This is disabled by default because Vulkan brings in several libraries that can cause symbol version conflicts in wrapped programs. Your mileage may vary.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/targets/generic-linux/nixgl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/targets/generic-linux/nixgl.nix)
