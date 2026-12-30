---
title: "services.emacs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.emacs"
license: "MIT"
options: 5
---

# services.emacs

## `services.emacs.enable`

Whether to enable a user service for the Emacs daemon. Use `emacsclient` to connect to the daemon. If `true`, `services.emacs.install` is considered `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/editors/emacs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/emacs.nix)

## `services.emacs.package`

The emacs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.emacs
```

**Declared in:** [nixos/modules/services/editors/emacs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/emacs.nix)

## `services.emacs.defaultEditor`

When enabled, configures emacsclient to be the default editor using the EDITOR environment variable.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/editors/emacs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/emacs.nix)

## `services.emacs.install`

Whether to install a user service for the Emacs daemon. Once the service is started, use emacsclient to connect to the daemon.

The service must be manually started for each user with "systemctl --user start emacs" or globally through `services.emacs.enable`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/editors/emacs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/emacs.nix)

## `services.emacs.startWithGraphical`

Start emacs with the graphical session instead of any session. Without this, emacs clients will not be able to create frames in the graphical session.

**Type:** `boolean`

**Default:**

```nix
config.services.xserver.enable
```

**Declared in:** [nixos/modules/services/editors/emacs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/emacs.nix)
