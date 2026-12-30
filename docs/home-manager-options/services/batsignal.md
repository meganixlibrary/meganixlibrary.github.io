---
title: "services.batsignal"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/batsignal.html"
license: "MIT"
options: 3
---

# services.batsignal

## `services.batsignal.enable`

Whether to enable Batsignal Battery Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/batsignal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/batsignal.nix)

## `services.batsignal.package`

The batsignal package to use.

**Type:** `package`

**Default:**

```nix
pkgs.batsignal
```

**Declared in:** [home-manager/modules/services/batsignal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/batsignal.nix)

## `services.batsignal.extraArgs`

Extra arguments to be passed to the batsignal executable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/batsignal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/batsignal.nix)
