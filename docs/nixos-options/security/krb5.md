---
title: "security.krb5"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.krb5"
license: "MIT"
options: 6
---

# security.krb5

## `security.krb5.enable`

Enable and configure Kerberos utilities

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/krb5](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/krb5)

## `security.krb5.package`

The krb5 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.krb5
```

**Example:**

```nix
heimdal
```

**Declared in:** [nixos/modules/security/krb5](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/krb5)

## `security.krb5.settings`

Structured contents of the `krb5.conf` file. See `krb5.conf(5)` for details about configuration.

**Type:** `open submodule of attribute set of attribute set of ((list of attribute set of ((list of (signed integer or string or boolean)) or signed integer or string or boolean)) or attribute set of ((list of (signed integer or string or boolean)) or signed integer or string or boolean) or (list of (signed integer or string or boolean)) or signed integer or string or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  domain_realm = {
    "mit.edu" = "ATHENA.MIT.EDU";
  };
  include = [
    "/run/secrets/secret-krb5.conf"
  ];
  includedir = [
    "/run/secrets/secret-krb5.conf.d"
  ];
  libdefaults = {
    default_realm = "ATHENA.MIT.EDU";
  };
  logging = {
    admin_server = "SYSLOG:NOTICE";
    default = "SYSLOG:NOTICE";
    kdc = "SYSLOG:NOTICE";
  };
  realms = {
    "ATHENA.MIT.EDU" = {
      admin_server = "athena.mit.edu";
      kdc = [
        "athena01.mit.edu"
        "athena02.mit.edu"
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/security/krb5](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/krb5)

## `security.krb5.settings.include`

Files to include in the Kerberos configuration.

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/krb5](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/krb5)

## `security.krb5.settings.includedir`

Directories containing files to include in the Kerberos configuration.

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/krb5](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/krb5)

## `security.krb5.settings.module`

Modules to obtain Kerberos configuration from.

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/krb5](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/krb5)
