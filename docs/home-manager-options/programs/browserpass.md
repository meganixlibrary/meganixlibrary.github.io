---
title: "programs.browserpass"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/browserpass.html"
license: "MIT"
options: 3
---

# programs.browserpass

## `programs.browserpass.enable`

Whether to enable the browserpass extension host application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/browserpass.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/browserpass.nix)

## `programs.browserpass.package`

The browserpass package to use.

**Type:** `package`

**Default:**

```nix
pkgs.browserpass
```

**Declared in:** [home-manager/modules/programs/browserpass.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/browserpass.nix)

## `programs.browserpass.browsers`

Which browsers to install browserpass for

**Type:** `list of (one of "brave", "chrome", "chromium", "firefox", "librewolf", "vivaldi")`

**Default:**

```nix
[
  "brave"
  "chrome"
  "chromium"
  "firefox"
  "librewolf"
  "vivaldi"
]
```

**Example:**

```nix
[
  "firefox"
]
```

**Declared in:** [home-manager/modules/programs/browserpass.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/browserpass.nix)
