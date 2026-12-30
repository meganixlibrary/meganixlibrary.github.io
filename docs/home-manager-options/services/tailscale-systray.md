---
title: "services.tailscale-systray"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/tailscale-systray.html"
license: "MIT"
options: 3
---

# services.tailscale-systray

## `services.tailscale-systray.enable`

Whether to enable Official Tailscale systray application for Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/tailscale-systray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tailscale-systray.nix)

## `services.tailscale-systray.package`

The tailscale package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tailscale
```

**Declared in:** [home-manager/modules/services/tailscale-systray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tailscale-systray.nix)

## `services.tailscale-systray.theme`

Color theme to use for the Tailscale icon.

**Type:** `null or one of "dark", "dark:nobg", "light", "light:nobg"`

**Default:**

```nix
null
```

**Example:**

```nix
"dark:nobg"
```

**Declared in:** [home-manager/modules/services/tailscale-systray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tailscale-systray.nix)
