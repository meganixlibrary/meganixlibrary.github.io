---
title: "programs.borgmatic"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/borgmatic.html"
license: "MIT"
options: 6
---

# programs.borgmatic

## `programs.borgmatic.enable`

Whether to enable Borgmatic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/borgmatic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/borgmatic.nix)

## `programs.borgmatic.package`

The borgmatic package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.borgmatic
```

**Declared in:** [home-manager/modules/programs/borgmatic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/borgmatic.nix)

## `programs.borgmatic.backups`

Borgmatic allows for several named backup configurations, each with its own source directories and repositories.

**Type:** `attribute set of (submodule)`

**Example:**

```nix
{
  personal.settings = {
    source_directories = [ "/home/me/personal" ];
    repositories = [ { path = "ssh://myuser@myserver.com/./personal-repo"; } ];
  };
  work.settings = {
    source_directories = [ "/home/me/work" ];
    repositories = [ { path = "ssh://myuser@myserver.com/./work-repo"; } ];
  };
};
```

**Declared in:** [home-manager/modules/programs/borgmatic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/borgmatic.nix)

## `programs.borgmatic.backups.<name>.location.excludeHomeManagerSymlinks`

Whether to exclude Home Manager generated symbolic links from the backups. This facilitates restoring the whole home directory when the Nix store doesn't contain the latest Home Manager generation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/borgmatic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/borgmatic.nix)

## `programs.borgmatic.backups.<name>.settings`

Native borgmatic YAML settings for this backup. Deprecated section options are forwarded into settings and emit migration warnings. Define new configuration here to avoid the legacy aliases.

Home Manager exclusions append to `exclude_from`; use `lib.mkForce` to replace the list.

Top-level null values are omitted, so enable hooks that take no options, such as `zfs`, `btrfs`, or `lvm`, with `{ }` instead of `null`. Deprecated aliases define settings at normal priority, so a `lib.mkDefault` on the whole settings value is ignored while any alias is set; apply it to individual keys instead.

See <https://github.com/borgmatic-collective/borgmatic/blob/main/borgmatic/config/schema.yaml> for the available settings.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/borgmatic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/borgmatic.nix)

## `programs.borgmatic.checkConfig`

If enabled and package is not null, validates the generated config file.

**Type:** `boolean`

**Default:**

```nix
programs.borgmatic.package != null
```

**Declared in:** [home-manager/modules/programs/borgmatic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/borgmatic.nix)
