---
title: "programs.dconf"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dconf"
license: "MIT"
options: 3
---

# programs.dconf

## `programs.dconf.enable`

Whether to enable dconf.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dconf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dconf.nix)

## `programs.dconf.packages`

A list of packages which provide dconf profiles and databases in `/etc/dconf`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/dconf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dconf.nix)

## `programs.dconf.profiles`

Attrset of dconf profiles. By default the `user` profile is used which ends up in `/etc/dconf/profile/user`.

**Type:** `attribute set of (absolute path or package or (submodule))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # A "user" profile with a database
  user.databases = [
    {
      settings = { };
    }
  ];
  # A "bar" profile from a package
  bar = pkgs.bar-dconf-profile;
  # A "foo" profile from a path
  foo = ${./foo}
};
```

**Declared in:** [nixos/modules/programs/dconf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dconf.nix)
