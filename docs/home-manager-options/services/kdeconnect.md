---
title: "services.kdeconnect"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/kdeconnect.html"
license: "MIT"
options: 3
---

# services.kdeconnect

## `services.kdeconnect.enable`

Whether to enable KDE connect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/kdeconnect.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kdeconnect.nix)

## `services.kdeconnect.package`

The kdeconnect-kde package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.kdeconnect-kde
```

**Declared in:** [home-manager/modules/services/kdeconnect.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kdeconnect.nix)

## `services.kdeconnect.indicator`

Whether to enable kdeconnect-indicator service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/kdeconnect.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kdeconnect.nix)
