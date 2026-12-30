---
title: "services.firebird"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.firebird"
license: "MIT"
options: 5
---

# services.firebird

## `services.firebird.enable`

Whether to enable the Firebird super server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/firebird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/firebird.nix)

## `services.firebird.package`

The firebird package to use. For SuperServer use override: `pkgs.firebird_3.override { superServer = true; };`

**Type:** `package`

**Default:**

```nix
pkgs.firebird
```

**Example:**

```nix
firebird_3
```

**Declared in:** [nixos/modules/services/databases/firebird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/firebird.nix)

## `services.firebird.baseDir`

Location containing data/ and system/ directories. data/ stores the databases, system/ stores the password database security2.fdb.

**Type:** `string`

**Default:**

```nix
"/var/lib/firebird"
```

**Declared in:** [nixos/modules/services/databases/firebird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/firebird.nix)

## `services.firebird.port`

Port Firebird uses.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3050
```

**Declared in:** [nixos/modules/services/databases/firebird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/firebird.nix)

## `services.firebird.user`

User account under which firebird runs.

**Type:** `string`

**Default:**

```nix
"firebird"
```

**Declared in:** [nixos/modules/services/databases/firebird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/firebird.nix)
