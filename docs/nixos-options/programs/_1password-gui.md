---
title: "programs._1password-gui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs._1password-gui"
license: "MIT"
options: 4
---

# programs.\_1password-gui

## `programs._1password-gui.enable`

Whether to enable the 1Password GUI application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/\_1password-gui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/_1password-gui.nix)

## `programs._1password-gui.package`

The 1Password GUI package to use.

**Type:** `package`

**Default:**

```nix
pkgs._1password-gui
```

**Declared in:** [nixos/modules/programs/\_1password-gui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/_1password-gui.nix)

## `programs._1password-gui.customAllowedBrowsers`

By default, the 1Password browser extension will connect to the 1Password app in many common web browsers, including Chrome, Firefox, Edge, Brave, and Arc. If you want to connect the 1Password app to an unsupported browser, you can specify additional browsers using this option. Refer to <https://support.1password.com/additional-browsers/?linux> for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
["opera" "vivaldi-bin"]
```

**Declared in:** [nixos/modules/programs/\_1password-gui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/_1password-gui.nix)

## `programs._1password-gui.polkitPolicyOwners`

A list of users who should be able to integrate 1Password with polkit-based authentication mechanisms.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
["user1" "user2" "user3"]
```

**Declared in:** [nixos/modules/programs/\_1password-gui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/_1password-gui.nix)
