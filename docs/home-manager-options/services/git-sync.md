---
title: "services.git-sync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/git-sync.html"
license: "MIT"
options: 7
---

# services.git-sync

## `services.git-sync.enable`

Whether to enable git-sync services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)

## `services.git-sync.package`

The git-sync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git-sync
```

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)

## `services.git-sync.repositories`

The repositories that should be synchronized.

**Type:** `attribute set of (submodule)`

**Example:**

```nix
{
  xyz = {
    path = "${config.home.homeDirectory}/foo/home-manager";
    uri = "git@github.com:nix-community/home-manager.git";
    interval = 1000;
  };
}
```

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)

## `services.git-sync.repositories.<name>.extraPackages`

Extra packages available to git-sync.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ git-crypt ]
```

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)

## `services.git-sync.repositories.<name>.interval`

The interval, specified in seconds, at which the synchronization will be triggered even without filesystem changes.

**Type:** `signed integer`

**Default:**

```nix
500
```

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)

## `services.git-sync.repositories.<name>.path`

The path at which to sync the repository

**Type:** `absolute path`

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)

## `services.git-sync.repositories.<name>.uri`

The URI of the remote to be synchronized. This is only used in the event that the directory does not already exist. See <https://git-scm.com/docs/git-clone#_git_urls> for the supported URIs.

This option is not supported on Darwin.

**Type:** `string`

**Example:**

```nix
"git+ssh://user@example.com:/~[user]/path/to/repo.git"
```

**Declared in:** [home-manager/modules/services/git-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/git-sync.nix)
