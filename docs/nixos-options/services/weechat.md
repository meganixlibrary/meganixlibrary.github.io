---
title: "services.weechat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.weechat"
license: "MIT"
options: 6
---

# services.weechat

## `services.weechat.enable`

Whether to enable weechat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/weechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/weechat.nix)

## `services.weechat.package`

The weechat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.weechat
```

**Declared in:** [nixos/modules/services/misc/weechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/weechat.nix)

## `services.weechat.binary`

Binary to execute.

**Type:** `absolute path`

**Default:**

```nix
"${cfg.package}/bin/weechat"
```

**Example:**

```nix
"${cfg.package}/bin/weechat-headless"
```

**Declared in:** [nixos/modules/services/misc/weechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/weechat.nix)

## `services.weechat.headless`

Allows specifying if weechat should run in TUI or headless mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/weechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/weechat.nix)

## `services.weechat.root`

Weechat state directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/weechat"
```

**Declared in:** [nixos/modules/services/misc/weechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/weechat.nix)

## `services.weechat.sessionName`

Name of the `screen` session for weechat.

**Type:** `string`

**Default:**

```nix
"weechat-screen"
```

**Declared in:** [nixos/modules/services/misc/weechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/weechat.nix)
