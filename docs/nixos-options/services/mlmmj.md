---
title: "services.mlmmj"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mlmmj"
license: "MIT"
options: 6
---

# services.mlmmj

## `services.mlmmj.enable`

Enable mlmmj

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/mlmmj.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mlmmj.nix)

## `services.mlmmj.group`

mailinglist local group

**Type:** `string`

**Default:**

```nix
"mlmmj"
```

**Declared in:** [nixos/modules/services/mail/mlmmj.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mlmmj.nix)

## `services.mlmmj.listDomain`

Set the mailing list domain

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/mail/mlmmj.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mlmmj.nix)

## `services.mlmmj.mailLists`

The collection of hosted maillists

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/mlmmj.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mlmmj.nix)

## `services.mlmmj.maintInterval`

Time interval between mlmmj-maintd runs, see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for format information.

**Type:** `string`

**Default:**

```nix
"20min"
```

**Declared in:** [nixos/modules/services/mail/mlmmj.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mlmmj.nix)

## `services.mlmmj.user`

mailinglist local user

**Type:** `string`

**Default:**

```nix
"mlmmj"
```

**Declared in:** [nixos/modules/services/mail/mlmmj.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mlmmj.nix)
