---
title: "security.shadow"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.shadow"
license: "MIT"
options: 2
---

# security.shadow

## `security.shadow.enable`

Enable the shadow authentication suite, which provides critical programs such as su, login, passwd.

Note: This is currently experimental. Only disable this if you're confident that you can recover your system if it breaks.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.shadow.su.package`

The su package to use. This can be overridden by other modules (e.g. sudo-rs) to provide an alternative `su` implementation.

**Type:** `package`

**Default:**

```nix
pkgs.shadow.su
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)
