---
title: "services.memos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.memos"
license: "MIT"
options: 8
---

# services.memos

## `services.memos.enable`

Whether to enable Memos note-taking.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.package`

The Memos package to use.

**Type:** `package`

**Default:**

```nix
pkgs.memos
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.dataDir`

Specifies the directory where Memos will store its data.

> **Note:** It will be automatically created with the permissions of [`services.memos.user`](#servicesmemosuser) and [`services.memos.group`](#servicesmemosgroup).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/memos/"
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.environmentFile`

The environment file to use when starting Memos.

> **Note:** By default, generated from [`services.memos.settings`](#servicesmemossettings).

**Type:** `absolute path`

**Default:**

generated from [`services.memos.settings`](#servicesmemossettings)

**Example:**

```nix
"/var/lib/memos/memos.env"
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.group`

The group to run Memos as.

> **Note:** If changing the default value, **you** are responsible of creating the corresponding group with [`users.groups`](../users/groups.md#usersgroups-1).

**Type:** `string`

**Default:**

```nix
"memos"
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.openFirewall`

Whether to enable opening the ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.settings`

The environment variables to configure Memos.

> **Note:** At time of writing, there is no clear documentation about possible values. It's possible to convert CLI flags into these variables. Example : CLI flag "--unix-sock" converts to `MEMOS_UNIX_SOCK`.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{
  MEMOS_MODE = "prod";
  MEMOS_ADDR = "127.0.0.1";
  MEMOS_PORT = "5230";
  MEMOS_DATA = config.services.memos.dataDir;
  MEMOS_DRIVER = "sqlite";
  MEMOS_INSTANCE_URL = "http://localhost:5230";
}
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)

## `services.memos.user`

The user to run Memos as.

> **Note:** If changing the default value, **you** are responsible of creating the corresponding user with [`users.users`](../users/users.md#usersusers-1).

**Type:** `string`

**Default:**

```nix
"memos"
```

**Declared in:** [nixos/modules/services/misc/memos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/memos.nix)
