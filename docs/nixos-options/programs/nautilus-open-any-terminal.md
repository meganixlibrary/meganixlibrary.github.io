---
title: "programs.nautilus-open-any-terminal"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nautilus-open-any-terminal"
license: "MIT"
options: 2
---

# programs.nautilus-open-any-terminal

## `programs.nautilus-open-any-terminal.enable`

Whether to enable nautilus-open-any-terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nautilus-open-any-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nautilus-open-any-terminal.nix)

## `programs.nautilus-open-any-terminal.terminal`

The terminal emulator to add to context-entry of nautilus. Supported terminal emulators are listed in <https://github.com/Stunkymonkey/nautilus-open-any-terminal#supported-terminal-emulators>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/nautilus-open-any-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nautilus-open-any-terminal.nix)
