---
title: "services.status-notifier-watcher"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/status-notifier-watcher.html"
license: "MIT"
options: 2
---

# services.status-notifier-watcher

## `services.status-notifier-watcher.enable`

Whether to enable Status Notifier Watcher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/status-notifier-watcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/status-notifier-watcher.nix)

## `services.status-notifier-watcher.package`

The status-notifier-item package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haskellPackages.status-notifier-item
```

**Declared in:** [home-manager/modules/services/status-notifier-watcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/status-notifier-watcher.nix)
