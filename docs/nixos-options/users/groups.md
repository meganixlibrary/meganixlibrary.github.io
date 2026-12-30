---
title: "users.groups"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=users.groups"
license: "MIT"
options: 4
---

# users.groups

## `users.groups`

Additional groups to be created automatically by the system.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hackers = { };
  students = {
    gid = 1001;
  };
}
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.groups.<name>.gid`

The group GID. If the GID is null, a free GID is picked on activation.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.groups.<name>.members`

The user names of the group members, added to the `/etc/group` file.

**Type:** `list of (string, not containing newlines or colons)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `users.groups.<name>.name`

The name of the group. If undefined, the name of the attribute set will be used.

**Type:** `string, not containing newlines or colons`

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)
