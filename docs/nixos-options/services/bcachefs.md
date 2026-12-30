---
title: "services.bcachefs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bcachefs"
license: "MIT"
options: 3
---

# services.bcachefs

## `services.bcachefs.autoScrub.enable`

Whether to enable regular bcachefs scrub.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems/bcachefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/bcachefs.nix)

## `services.bcachefs.autoScrub.fileSystems`

List of paths to bcachefs filesystems to regularly call `bcachefs scrub` on. Defaults to all mount points with bcachefs filesystems.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/"
]
```

**Declared in:** [nixos/modules/tasks/filesystems/bcachefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/bcachefs.nix)

## `services.bcachefs.autoScrub.interval`

Systemd calendar expression for when to scrub bcachefs filesystems. The recommended period is a month but could be less. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information on the syntax.

**Type:** `string`

**Default:**

```nix
"monthly"
```

**Example:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/tasks/filesystems/bcachefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/bcachefs.nix)
