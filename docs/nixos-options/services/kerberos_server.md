---
title: "services.kerberos_server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kerberos_server"
license: "MIT"
options: 11
---

# services.kerberos_server

## `services.kerberos_server.enable`

Whether to enable the kerberos authentication server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.extraKDCArgs`

Extra arguments to pass to the KDC process. See `kdc(8)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings`

Settings for the kerberos server of choice.

See the following documentation:

- Heimdal: `kdc.conf(5)`
- MIT Kerberos: <https://web.mit.edu/kerberos/krb5-1.21/doc/admin/conf_files/kdc_conf.html>

**Type:** `open submodule of attribute set of attribute set of ((list of attribute set of ((list of (signed integer or string or boolean)) or signed integer or string or boolean)) or attribute set of ((list of (signed integer or string or boolean)) or signed integer or string or boolean) or (list of (signed integer or string or boolean)) or signed integer or string or boolean)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.include`

Files to include in the Kerberos configuration.

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.includedir`

Directories containing files to include in the Kerberos configuration.

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.module`

Modules to obtain Kerberos configuration from.

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.realms`

The realm(s) to serve keys for.

**Type:** `attribute set of (open submodule of attribute set of ((list of attribute set of ((list of (signed integer or string or boolean)) or signed integer or string or boolean)) or attribute set of ((list of (signed integer or string or boolean)) or signed integer or string or boolean) or (list of (signed integer or string or boolean)) or signed integer or string or boolean))`

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.realms.<name>.acl`

The privileges granted to a user.

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    access = "all";
    principal = "*/admin";
  }
  {
    access = "all";
    principal = "admin";
  }
]
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.realms.<name>.acl.*.access`

The changes the principal is allowed to make.

> **Important:** The "all" permission does not imply the "get-keys" permission. This is consistent with the behavior of both MIT Kerberos and Heimdal.

> **Warning:** Value "all" is allowed as a list member only if it appears alone or accompanied by "get-keys". Any other combination involving "all" will raise an exception.

**Type:** `(list of (one of "all", "add", "cpw", "delete", "get-keys", "get", "list", "modify")) or string convertible to it`

**Default:**

```nix
"all"
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.realms.<name>.acl.*.principal`

Which principal the rule applies to

**Type:** `string`

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)

## `services.kerberos_server.settings.realms.<name>.acl.*.target`

The principals that 'access' applies to.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/system/kerberos/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/kerberos/default.nix)
