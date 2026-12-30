---
title: "programs.fcast-receiver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.fcast-receiver"
license: "MIT"
options: 3
---

# programs.fcast-receiver

## `programs.fcast-receiver.enable`

Whether to enable FCast Receiver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/fcast-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fcast-receiver.nix)

## `programs.fcast-receiver.package`

The fcast-receiver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fcast-receiver
```

**Declared in:** [nixos/modules/programs/fcast-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fcast-receiver.nix)

## `programs.fcast-receiver.openFirewall`

Open ports needed for the functionality of the program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/fcast-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fcast-receiver.nix)
