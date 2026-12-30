---
title: "security.rtkit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.rtkit"
license: "MIT"
options: 3
---

# security.rtkit

## `security.rtkit.enable`

Whether to enable the RealtimeKit system service, which hands out realtime scheduling priority to user processes on demand. For example, PulseAudio and PipeWire use this to acquire realtime priority.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/rtkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/rtkit.nix)

## `security.rtkit.package`

The rtkit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rtkit
```

**Declared in:** [nixos/modules/security/rtkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/rtkit.nix)

## `security.rtkit.args`

Command-line options for `rtkit-daemon`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--our-realtime-priority=29"
  "--max-realtime-priority=28"
]
```

**Declared in:** [nixos/modules/security/rtkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/rtkit.nix)
