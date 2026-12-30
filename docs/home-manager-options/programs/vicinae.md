---
title: "programs.vicinae"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vicinae.html"
license: "MIT"
options: 11
---

# programs.vicinae

## `programs.vicinae.enable`

Whether to enable vicinae launcher daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.enableFirefoxIntegration`

Whether to install the native messaging host for the [Vicinae Firefox extension](https://addons.mozilla.org/en-US/firefox/addon/vicinae/). Enable this explicitly if Firefox is installed outside Home Manager. For [`home.stateVersion`](../home.md#homestateversion) before 26.11, this defaults to true.

**Type:** `boolean`

**Default:**

```nix
lib.versionOlder config.home.stateVersion "26.11" || (config.programs.firefox.enable or false)
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.enableLibrewolfIntegration`

Whether to install the native messaging host for the [Vicinae Firefox extension](https://addons.mozilla.org/en-US/firefox/addon/vicinae/) in LibreWolf. Enable this explicitly if LibreWolf is installed outside Home Manager. For [`home.stateVersion`](../home.md#homestateversion) before 26.11, this defaults to [`programs.vicinae.enableFirefoxIntegration`](#programsvicinaeenablefirefoxintegration).

**Type:** `boolean`

**Default:**

```nix
if lib.versionOlder config.home.stateVersion "26.11" then
  config.programs.vicinae.enableFirefoxIntegration
else
  config.programs.librewolf.enable or false
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.package`

The vicinae package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.vicinae
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.extensions`

List of Vicinae extensions to install.

You can use the `config.lib.vicinae.mkExtension` and `config.lib.vicinae.mkRayCastExtension` functions to create them, like:

```nix
 [
  (config.lib.vicinae.mkExtension {
    name = "test-extension";
    npmDepsHash = "sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=";
    src =
      pkgs.fetchFromGitHub {
        owner = "schromp";
        repo = "vicinae-extensions";
        rev = "f8be5c89393a336f773d679d22faf82d59631991";
        sha256 = "sha256-zk7WIJ19ITzRFnqGSMtX35SgPGq0Z+M+f7hJRbyQugw=";
      }
      + "/test-extension";
  })
  (config.lib.vicinae.mkRayCastExtension {
    name = "gif-search";
    sha256 = "sha256-G7il8T1L+P/2mXWJsb68n4BCbVKcrrtK8GnBNxzt73Q=";
    rev = "4d417c2dfd86a5b2bea202d4a7b48d8eb3dbaeb1";
    npmDepsHash = "sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=";
  })
  (config.lib.vicinae.mkRayCastExtension {
    name = "my-local-raycast-extension";
    src = ./extensions/my-local-raycast-extension;
  })
 ],
```

Set `npmDepsHash` when `src` is produced by a fetcher such as `pkgs.fetchFromGitHub` or `pkgs.fetchgit`; otherwise dependency import reads `package-lock.json` from the fetched source during evaluation.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.mutableSettings`

Whether to load declarative settings through `VICINAE_OVERRIDES`, leaving `vicinae/settings.json` writable by Vicinae. Declarative settings override changes to the same keys in the user file. Requires Vicinae 0.20.6 or later, which supports `VICINAE_OVERRIDES`. When [`programs.vicinae.package`](#programsvicinaepackage) is null, the externally installed Vicinae is assumed to support this feature. Declarative settings are written to `$XDG_CONFIG_HOME/vicinae/home-manager.json`. Use absolute or `~/` paths for declared imports; relative imports resolve against the generated file in the Nix store. Imported settings also override the user file. The installed declarative settings path must not contain a colon, because `VICINAE_OVERRIDES` is a colon-separated list of paths. The user service receives `VICINAE_OVERRIDES` directly. Otherwise, start Vicinae from a session that loads [`home.sessionVariables`](../home.md#homesessionvariables).

Before disabling this option while [`programs.vicinae.settings`](#programsvicinaesettings) is non-empty, remove or back up the Vicinae-owned `$XDG_CONFIG_HOME/vicinae/settings.json`. Home Manager otherwise treats it as a file collision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.settings`

Settings written as JSON to `$XDG_CONFIG_HOME/vicinae/settings.json` or to `$XDG_CONFIG_HOME/vicinae/home-manager.json` when [`programs.vicinae.mutableSettings`](#programsvicinaemutablesettings) is enabled. See `vicinae config default`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  favicon_service = "twenty";
  font = {
    normal = {
      size = 10;
    };
  };
  pop_to_root_on_close = false;
  search_files_in_root = false;
  theme = {
    dark = {
      name = "vicinae-dark";
    };
    light = {
      name = "vicinae-light";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.systemd.enable`

Whether to enable vicinae systemd integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.systemd.autoStart`

If the vicinae daemon should be started automatically

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.systemd.target`

The systemd target that will automatically start the vicinae service.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)

## `programs.vicinae.themes`

Theme settings to add to the themes folder in `~/.config/vicinae/themes`. See <https://docs.vicinae.com/theming/getting-started> for supported values.

The attribute name of the theme will be the name of theme file, e.g. `base16-default-dark` will be `base16-default-dark.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  catppuccin-mocha = {
    meta = {
      version = 1;
      name = "Catppuccin Mocha";
      description = "Cozy feeling with color-rich accents";
      variant = "dark";
      icon = "icons/catppuccin-mocha.png";
      inherits = "vicinae-dark";
    };

    colors = {
      core = {
        background = "#1E1E2E";
        foreground = "#CDD6F4";
        secondary_background = "#181825";
        border = "#313244";
        accent = "#89B4FA";
      };
      accents = {
        blue = "#89B4FA";
        green = "#A6E3A1";
        magenta = "#F5C2E7";
        orange = "#FAB387";
        purple = "#CBA6F7";
        red = "#F38BA8";
        yellow = "#F9E2AF";
        cyan = "#94E2D5";
      };
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/vicinae](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vicinae)
