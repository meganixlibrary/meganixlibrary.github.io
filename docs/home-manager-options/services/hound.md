---
title: "services.hound"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hound.html"
license: "MIT"
options: 6
---

# services.hound

## `services.hound.enable`

Whether to enable hound.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hound.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hound.nix)

## `services.hound.package`

The hound package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hound
```

**Declared in:** [home-manager/modules/services/hound.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hound.nix)

## `services.hound.databasePath`

The Hound database path.

**Type:** `absolute path`

**Default:**

```nix
"$XDG_DATA_HOME/hound"
```

**Declared in:** [home-manager/modules/services/hound.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hound.nix)

## `services.hound.listenAddress`

Listen address of the Hound daemon.

**Type:** `string`

**Default:**

```nix
"localhost:6080"
```

**Declared in:** [home-manager/modules/services/hound.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hound.nix)

## `services.hound.maxConcurrentIndexers`

Limit the amount of concurrent indexers.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2
```

**Declared in:** [home-manager/modules/services/hound.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hound.nix)

## `services.hound.repositories`

The repository configuration.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SomeGitRepo = {
    url = "https://www.github.com/YourOrganization/RepoOne.git";
    ms-between-poll = 10000;
    exclude-dot-files = true;
  };
}
```

**Declared in:** [home-manager/modules/services/hound.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hound.nix)
