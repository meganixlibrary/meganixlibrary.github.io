---
title: "users"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=users"
license: "MIT"
options: 8
---

# users

More options under `users` are on their own pages: see [the list](index/specialisation-zramSwap.md#options-under-users).

## `users.allowNoPasswordLogin`

Disable checking that at least the `root` user or a user in the `wheel` group can log in using a password or an SSH key.

WARNING: enabling this can lock you out of your system. Enable this only if you know what are you doing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.defaultUserHome`

The default home directory for normal users.

**Type:** `string`

**Default:**

```nix
"/home"
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.defaultUserShell`

This option defines the default shell assigned to user accounts. This can be either a full system path or a shell package.

This must not be a store path, since the path is used outside the store (in particular in /etc/passwd).

**Type:** `absolute path or package`

**Default:**

```nix
"/bin/sh"
```

**Example:**

```nix
pkgs.zsh
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `users.enforceIdUniqueness`

Whether to require that no two users/groups share the same uid/gid.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.manageLingering`

Whether to manage whether users linger or not.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.motd`

Message of the day shown to users when they log in.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"Today is Sweetmorn, the 4th day of The Aftermath in the YOLD 3178."
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `users.motdFile`

A file containing the message of the day shown to users when they log in.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/motd"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `users.mutableUsers`

If set to `true`, you are free to add new users and groups to the system with the ordinary `useradd` and `groupadd` commands. On system activation, the existing contents of the `/etc/passwd` and `/etc/group` files will be merged with the contents generated from the `users.users` and `users.groups` options. The initial password for a user will be set according to `users.users`, but existing passwords will not be changed.

> **Warning:** If set to `false`, the contents of the user and group files will simply be replaced on system activation. This also holds for the user passwords; all changed passwords will be reset according to the `users.users` configuration on activation.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)
