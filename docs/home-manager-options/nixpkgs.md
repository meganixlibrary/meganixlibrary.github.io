---
title: "nixpkgs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/nixpkgs.html"
license: "MIT"
options: 2
---

# nixpkgs

## `nixpkgs.config`

The configuration of the Nix Packages collection. (For details, see the Nixpkgs documentation.) It allows you to set package configuration options.

If `null`, then configuration is taken from the fallback location, for example, `~/.config/nixpkgs/config.nix`.

Note, this option will not apply outside your Home Manager configuration like when installing manually through `nix-env`. If you want to apply it both inside and outside Home Manager you can put it in a separate file and include something like

```nix
  nixpkgs.config = import ./nixpkgs-config.nix;
  xdg.configFile."nixpkgs/config.nix".source = ./nixpkgs-config.nix;
```

in your Home Manager configuration.

**Type:** `null or (nixpkgs config)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  allowBroken = true;
}
```

**Declared in:** [home-manager/modules/misc/nixpkgs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/nixpkgs.nix)

## `nixpkgs.overlays`

List of overlays to use with the Nix Packages collection. (For details, see the Nixpkgs documentation.) It allows you to override packages globally. This is a function that takes as an argument the *original* Nixpkgs. The first argument should be used for finding dependencies, and the second should be used for overriding recipes.

If `null`, then the overlays are taken from the fallback location, for example, `~/.config/nixpkgs/overlays`.

Like `nixpkgs.config` this option only applies within the Home Manager configuration. See `nixpkgs.config` for a suggested setup that works both internally and externally.

**Type:** `null or (list of (nixpkgs overlay))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  (final: prev: {
    openssh = prev.openssh.override {
      hpnSupport = true;
      withKerberos = true;
      kerberos = final.libkrb5;
    };
  })
]
```

**Declared in:** [home-manager/modules/misc/nixpkgs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/nixpkgs.nix)
