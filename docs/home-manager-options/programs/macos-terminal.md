---
title: "programs.macos-terminal"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/macos-terminal.html"
license: "MIT"
options: 6
---

# programs.macos-terminal

## `programs.macos-terminal.enable`

Whether to enable macOS Terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/macos-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/macos-terminal.nix)

## `programs.macos-terminal.preferences`

Options controlling how Terminal.app preferences are applied and managed.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    importSettings = true;
    writeFile = false;
  }
''
```

**Declared in:** [home-manager/modules/programs/macos-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/macos-terminal.nix)

## `programs.macos-terminal.preferences.importSettings`

Whether to import the generated plist into the `com.apple.Terminal` preferences domain during activation.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/macos-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/macos-terminal.nix)

## `programs.macos-terminal.preferences.writeFile`

Whether to write the generated plist into the `~/Library/Preferences/com.apple.Terminal.plist` file during activation.

This is primarily useful for inspection and testing purposes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/macos-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/macos-terminal.nix)

## `programs.macos-terminal.profiles`

Configuration settings for profiles within the Terminal.app application.

Each attribute name is used as the name of the profile, and the value defines the plist-compatible settings for that profile.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    Basic.settings = {
      FontAntialias = true;
      ShowActiveProcessInTitle = true;
    };
  
    "Red Sands".settings = {
      BackgroundAlphaInactive = 0.5;
      CommandString = "ssh compute";
    };
  }
''
```

**Declared in:** [home-manager/modules/programs/macos-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/macos-terminal.nix)

## `programs.macos-terminal.profiles.<name>.settings`

Raw plist-compatible settings for profiles within the Terminal.app application.

This attribute set is intended for simple settings that have a well defined mapping to plist properties.

Properties that are more obscure and require serialization as archived Cocoa objects, for example, are unsupported here - they may require dedicated module options in future.

Attribute names should reflect the name of plist properties understood by the Terminal.app application. Unknown attributes will still be serialized, but may remain unrecognised - and thus unhonored - by the Terminal.app application.

**Type:** `attribute set of (Property list (plist) value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    FontAntialias = true;
    ShowActiveProcessInTitle = true;
    ShowCommandKeyInTitle = true;
  };
''
```

**Declared in:** [home-manager/modules/programs/macos-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/macos-terminal.nix)
