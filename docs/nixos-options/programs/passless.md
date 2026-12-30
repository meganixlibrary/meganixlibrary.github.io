---
title: "programs.passless"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.passless"
license: "MIT"
options: 4
---

# programs.passless

## `programs.passless.enable`

Whether to enable passless.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/passless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/passless.nix)

## `programs.passless.package`

The passless package to use.

**Type:** `package`

**Default:**

```nix
pkgs.passless
```

**Declared in:** [nixos/modules/programs/passless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/passless.nix)

## `programs.passless.settings`

Configuration included in `config.toml`.

See <https://github.com/pando85/passless#configuration-1> for documentation or run `passless config print` to see default configuration.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  pass = {
    store-path = "/home/alice/.local/share/password-store";
  };
}
```

**Declared in:** [nixos/modules/programs/passless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/passless.nix)

## `programs.passless.users`

Users that intend to use passless and should be added to the fido group.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice"
]
```

**Declared in:** [nixos/modules/programs/passless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/passless.nix)
