---
title: "programs.pianobar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pianobar.html"
license: "MIT"
options: 5
---

# programs.pianobar

## `programs.pianobar.enable`

Whether to enable Enable pianobar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pianobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pianobar.nix)

## `programs.pianobar.package`

The pianobar package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pianobar
```

**Declared in:** [home-manager/modules/programs/pianobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pianobar.nix)

## `programs.pianobar.settings`

Apply configurations for `pianobar` via key/value attributes.

Note; it is recommended to use `sops-nix`, or similar, secrets management solution for providing `programs.pianobar.settings.password_command` value.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  programs = {
    pianobar = {
      enable = true;
      settings = {
        password_command = "cat /run/secrets/pianobar/groovy-tunes";
        user = "groovy-tunes@example.com";
      };
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/pianobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pianobar.nix)

## `programs.pianobar.settings.password_command`

Command pianobar will use to access password for Pandora music service authentication

**Type:** `non-empty string`

**Example:**

```nix
"\"cat /run/secrets/pianobar/groovy-tunes\""
```

**Declared in:** [home-manager/modules/programs/pianobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pianobar.nix)

## `programs.pianobar.settings.user`

Username or email address for Pandora music service authentication

**Type:** `non-empty string`

**Example:**

```nix
"\"groovy-tunes@example.com\""
```

**Declared in:** [home-manager/modules/programs/pianobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pianobar.nix)
