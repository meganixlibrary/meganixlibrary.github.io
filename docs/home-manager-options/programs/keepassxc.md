---
title: "programs.keepassxc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/keepassxc.html"
license: "MIT"
options: 4
---

# programs.keepassxc

## `programs.keepassxc.enable`

Whether to enable KeePassXC.

> **Note:** When this flag is set, KeePassXC' builtin native messaging manifest for communication with its browser extension is automatically installed. This conflicts with KeePassXC' builtin installation mechanism. To prevent error messages, either set `programs.keepassxc.settings.Browser.UpdateBinaryPath` to `false`, or untick the checkbox
>
> Application Settings/ Browser Integration/ Advanced/ Update native messaging manifest files at startup
>
> in the GUI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keepassxc.nix)

## `programs.keepassxc.package`

The keepassxc package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.keepassxc
```

**Declared in:** [home-manager/modules/programs/keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keepassxc.nix)

## `programs.keepassxc.autostart`

Whether to start KeePassXC automatically on login through the XDG autostart mechanism.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keepassxc.nix)

## `programs.keepassxc.settings`

Configuration written to `$XDG_CONFIG_HOME/keepassxc/keepassxc.ini`.

See <https://github.com/keepassxreboot/keepassxc/blob/develop/src/core/Config.cpp> for the full list of options.

> **Note:** When the settings are non-empty, the configuration file will be linked into the Nix store and KeePassXC will report an access error for its configuration file. This is expected and can not be fixed in a way that aligns with Home Manager's principles. See [#8257](https://github.com/nix-community/home-manager/issues/8257) for more details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Browser = {
    Enabled = true;
  };
  GUI = {
    AdvancedSettings = true;
    ApplicationTheme = "dark";
    CompactMode = true;
    HidePasswords = true;
  };
  SSHAgent = {
    Enabled = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keepassxc.nix)
