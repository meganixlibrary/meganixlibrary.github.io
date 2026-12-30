---
title: "services.autorandr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/autorandr.html"
license: "MIT"
options: 5
---

# services.autorandr

## `services.autorandr.enable`

Whether to enable the Autorandr systemd service. This module is complementary to `programs.autorandr` which handles the configuration (profiles).

This user service will only trigger during `graphical-session.target` (i.e. when the user logs into the graphical session). It won't trigger when you plug or unplug monitors. If you want the user service to trigger on plug events, add this udev rule to your system configuration:

```nix
services.udev.extraRules = ''
  ACTION=="change", SUBSYSTEM=="drm", ENV{HOTPLUG}=="1", \
    TAG+="systemd", ENV{SYSTEMD_USER_WANTS}+="autorandr.service"
'';
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/autorandr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autorandr.nix)

## `services.autorandr.package`

The autorandr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.autorandr
```

**Declared in:** [home-manager/modules/services/autorandr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autorandr.nix)

## `services.autorandr.extraOptions`

Extra options to pass to Autorandr.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--force"
]
```

**Declared in:** [home-manager/modules/services/autorandr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autorandr.nix)

## `services.autorandr.ignoreLid`

Treat outputs as connected even if their lids are closed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/autorandr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autorandr.nix)

## `services.autorandr.matchEdid`

Match displays based on edid instead of name.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/autorandr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autorandr.nix)
