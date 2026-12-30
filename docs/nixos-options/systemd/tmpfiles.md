---
title: "systemd.tmpfiles"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.tmpfiles"
license: "MIT"
options: 9
---

# systemd.tmpfiles

## `systemd.tmpfiles.packages`

List of packages containing `systemd-tmpfiles` rules.

All files ending in .conf found in `«pkg»/lib/tmpfiles.d` will be included. If this folder does not exist or does not contain any files an error will be returned instead.

If a `lib` output is available, rules are searched there and only there. If there is no `lib` output it will fall back to `out` and if that does not exist either, the default output will be used.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.lvm2 ]
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.rules`

Rules for creation, deletion and cleaning of volatile and temporary files automatically. See [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html) for the exact format.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "d /tmp 1777 root root 10d"
]
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings`

Declare systemd-tmpfiles rules to create, delete, and clean up volatile and temporary files and directories.

Even though the service is called `*tmp*files` you can also create persistent files.

**Type:** `attribute set of attribute set of attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10-mypackage" = {
    "/var/lib/my-service/statefolder" = {
      d = {
        group = "root";
        mode = "0755";
        user = "root";
      };
    };
  };
}
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.age`

Delete a file when it reaches a certain age.

If a file or directory is older than the current time minus the age field, it is deleted.

If set to `"-"` no automatic clean-up is done.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"10d"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.argument`

An argument whose meaning depends on the type of operation.

Please see the upstream documentation for the meaning of this parameter in different situations: [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html)

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.group`

The group of the file.

This may either be a numeric ID or a user/group name.

If omitted or when set to `"-"`, the user and group of the user who invokes systemd-tmpfiles is used.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.mode`

The file access mode to use when creating this file or directory.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"0755"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.type`

The type of operation to perform on the file.

The type consists of a single letter and optionally one or more modifier characters.

Please see the upstream documentation for the available types and more details: [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html)

**Type:** `string`

**Default:**

```nix
"‹tmpfiles-type›"
```

**Example:**

```nix
"d"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.user`

The user of the file.

This may either be a numeric ID or a user/group name.

If omitted or when set to `"-"`, the user and group of the user who invokes systemd-tmpfiles is used.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)
