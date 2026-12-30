---
title: "services.xscreensaver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xscreensaver"
license: "MIT"
options: 3
---

# services.xscreensaver

## `services.xscreensaver.enable`

Whether to enable xscreensaver user service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/xscreensaver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xscreensaver.nix)

## `services.xscreensaver.package`

The xscreensaver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xscreensaver
```

**Declared in:** [nixos/modules/services/x11/xscreensaver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xscreensaver.nix)

## `services.xscreensaver.hooks`

An attrset of events and commands to run upon each event. Refer to <https://www.jwz.org/xscreensaver/man3.html> for supported events.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
# Reconfigure autorandr on screen wake up
{
  "RUN" = "${lib.getExe pkgs.autorandr} --change --ignore-lid";
};
```

**Declared in:** [nixos/modules/services/x11/xscreensaver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/xscreensaver.nix)
