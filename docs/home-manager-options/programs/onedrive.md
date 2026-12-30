---
title: "programs.onedrive"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/onedrive.html"
license: "MIT"
options: 3
---

# programs.onedrive

## `programs.onedrive.enable`

Whether to enable onedrive.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/onedrive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onedrive.nix)

## `programs.onedrive.package`

The onedrive package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.onedrive
```

**Declared in:** [home-manager/modules/programs/onedrive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onedrive.nix)

## `programs.onedrive.settings`

Configuration settings for Onedrive. All available options can be found at <https://github.com/abraunegg/onedrive/blob/master/config>.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    check_nomount = "false";
    check_nosync = "false";
    classify_as_big_delete = "1000";
    cleanup_local_files = "false";
    disable_notifications = "false";
    no_remote_delete = "false";
    rate_limit = "0";
    resync = "false";
    skip_dotfiles = "false";
  }
''
```

**Declared in:** [home-manager/modules/programs/onedrive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onedrive.nix)
