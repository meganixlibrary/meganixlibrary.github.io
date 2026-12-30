---
title: "services.automx2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.automx2"
license: "MIT"
options: 5
---

# services.automx2

## `services.automx2.enable`

Whether to enable automx2.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/automx2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/automx2.nix)

## `services.automx2.package`

The automx2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3Packages.automx2
```

**Declared in:** [nixos/modules/services/mail/automx2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/automx2.nix)

## `services.automx2.domain`

E-Mail-Domain for which mail client autoconfig/autoconfigure should be set up. The `autoconfig` and `autodiscover` subdomains are automatically prepended and set up with ACME. The names of those domains are hardcoded in the mail clients and are not configurable.

**Type:** `string`

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/mail/automx2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/automx2.nix)

## `services.automx2.port`

Port used by automx2.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4243
```

**Declared in:** [nixos/modules/services/mail/automx2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/automx2.nix)

## `services.automx2.settings`

Bootstrap json to populate database. See [docs](https://rseichter.github.io/automx2/#_sqlite) for details.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/automx2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/automx2.nix)
