---
title: "programs.whois"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.whois"
license: "MIT"
options: 5
---

# programs.whois

## `programs.whois.enable`

Whether to enable whois, an intelligent WHOIS client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/whois.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/whois.nix)

## `programs.whois.package`

The whois package to use.

**Type:** `package`

**Default:**

```nix
pkgs.whois
```

**Declared in:** [nixos/modules/programs/whois.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/whois.nix)

## `programs.whois.settings`

WHOIS configuration entries written to `/etc/whois.conf`.

Entries are written in the declared order, which matters when multiple patterns may match the same query.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    pattern = "\\.dn42$";
    server = "whois.dn42";
  }
  {
    pattern = "\\-DN42$";
    server = "whois.dn42";
  }
  {
    pattern = "^as424242[0-9]{4}$";
    server = "whois.dn42";
  }
  {
    pattern = "^172\\.2[0-3]\\.[0-9]{1,3}\\.[0-9]{1,3}(/(1[56789]|2[0-9]|3[012]))?$";
    server = "whois.dn42";
  }
]
```

**Declared in:** [nixos/modules/programs/whois.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/whois.nix)

## `programs.whois.settings.*.pattern`

Case-insensitive extended regular expression used to match the WHOIS object identifier.

**Type:** `string`

**Example:**

```nix
"\\.dn42$"
```

**Declared in:** [nixos/modules/programs/whois.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/whois.nix)

## `programs.whois.settings.*.server`

WHOIS server to use when `pattern` matches.

**Type:** `string`

**Example:**

```nix
"whois.dn42"
```

**Declared in:** [nixos/modules/programs/whois.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/whois.nix)
