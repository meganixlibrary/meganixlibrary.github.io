---
title: "services.imapnotify"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/imapnotify.html"
license: "MIT"
options: 3
---

# services.imapnotify

## `services.imapnotify.enable`

Whether to enable imapnotify.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `services.imapnotify.package`

The goimapnotify package to use.

**Type:** `package`

**Default:**

```nix
pkgs.goimapnotify
```

**Example:**

```nix
pkgs.imapnotify
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `services.imapnotify.path`

List of packages to provide in PATH for the imapnotify service.

Note, this does not apply to the Darwin launchd service.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)
