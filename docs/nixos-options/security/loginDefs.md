---
title: "security.loginDefs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.loginDefs"
license: "MIT"
options: 16
---

# security.loginDefs

## `security.loginDefs.package`

The shadow package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shadow
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.chfnRestrict`

Use chfn SUID to allow non-root users to change their account GECOS information.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings`

Config options for the /etc/login.defs file, that defines the site-specific configuration for the shadow password suite. See [`login.defs(5)`](https://man.archlinux.org/man/login.defs.5) man page for available options.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.DEFAULT_HOME`

Indicate if login is allowed if we can't cd to the home directory.

**Type:** `one of "yes", "no"`

**Default:**

```nix
"yes"
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.ENCRYPT_METHOD`

This defines the system default encryption algorithm for encrypting passwords.

**Type:** `one of "YESCRYPT", "SHA512", "SHA256", "MD5", "DES"`

**Default:**

```nix
"YESCRYPT"
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.GID_MAX`

Range of group IDs used for the creation of regular groups by useradd, groupadd, or newusers.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
29999
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.GID_MIN`

Range of group IDs used for the creation of regular groups by useradd, groupadd, or newusers.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.SYS_GID_MAX`

Range of group IDs used for the creation of system groups by useradd, groupadd, or newusers

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
999
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.SYS_GID_MIN`

Range of group IDs used for the creation of system groups by useradd, groupadd, or newusers

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
400
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.SYS_UID_MAX`

Range of user IDs used for the creation of system users by useradd or newusers.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
999
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.SYS_UID_MIN`

Range of user IDs used for the creation of system users by useradd or newusers.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
400
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.TTYGROUP`

The terminal permissions: the login tty will be owned by the TTYGROUP group, and the permissions will be set to TTYPERM

**Type:** `string`

**Default:**

```nix
"tty"
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.TTYPERM`

The terminal permissions: the login tty will be owned by the TTYGROUP group, and the permissions will be set to TTYPERM

**Type:** `string`

**Default:**

```nix
"0620"
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.UID_MAX`

Range of user IDs used for the creation of regular users by useradd or newusers.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
29999
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.UID_MIN`

Range of user IDs used for the creation of regular users by useradd or newusers.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)

## `security.loginDefs.settings.UMASK`

The file mode creation mask is initialized to this value.

**Type:** `string`

**Default:**

```nix
"077"
```

**Declared in:** [nixos/modules/programs/shadow.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/shadow.nix)
