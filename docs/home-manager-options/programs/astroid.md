---
title: "programs.astroid"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/astroid.html"
license: "MIT"
options: 4
---

# programs.astroid

## `programs.astroid.enable`

Whether to enable Astroid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)

## `programs.astroid.package`

The astroid package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.astroid
```

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)

## `programs.astroid.pollScript`

Script to run to fetch/update mails.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"mbsync gmail"
```

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)

## `programs.astroid.settings`

JSON settings for Astroid. Only configured values are written; Astroid supplies its built-in defaults for missing keys. When Astroid email accounts are configured, Home Manager adds their account settings, the notmuch config path, and the GPG path as per-key defaults. When settings are empty, no config file is written. Deprecated `extraConfig` forwards into settings with its definition priorities. Deprecated `externalEditor` sets `editor.cmd` and `editor.external_editor` at ordinary priority (100), so differing ordinary definitions of either key conflict with it and a stronger definition, such as `lib.mkForce`, wins.

Apply priorities to individual keys. A `lib.mkForce` on `accounts` drops generated account keys, and a weaker priority such as `lib.mkDefault` on a section with generated keys is ignored. Use `lib.mkForce` to set a generated section to a non-object value.

Editor command variables: `%1` is the file name, `%2` is the server name, and `%3` is the socket ID. See <https://github.com/astroidmail/astroid/wiki/Customizing-editor>. See <https://github.com/astroidmail/astroid/wiki/Configuration-Reference> for available settings.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  poll = {
    interval = "15";
  };
  thread_view = {
    gravatar = {
      enable = "false";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)
