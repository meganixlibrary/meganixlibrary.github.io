---
title: "services.strongswan"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.strongswan"
license: "MIT"
options: 7
---

# services.strongswan

## `services.strongswan.enable`

Whether to enable strongSwan.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)

## `services.strongswan.enabledPlugins`

A list of additional plugins to enable if `managePlugins` is true.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)

## `services.strongswan.ca`

A set of CAs (certification authorities) and their options for the ‘ca xxx’ sections of the `ipsec.conf` file.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  strongswan = {
    auto = "add";
    cacert = "/run/keys/strongswanCert.pem";
    crluri = "http://crl2.strongswan.org/strongswan.crl";
  };
}
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)

## `services.strongswan.connections`

A set of connections and their options for the ‘conn xxx’ sections of the `ipsec.conf` file.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "%default" = {
    keyexchange = "ikev2";
    keyingtries = "1";
  };
  roadwarrior = {
    auto       = "add";
    leftcert   = "/run/keys/moonCert.pem";
    leftid     = "@moon.strongswan.org";
    leftsubnet = "10.1.0.0/16";
    right      = "%any";
  };
}
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)

## `services.strongswan.managePlugins`

If set to true, this option will disable automatic plugin loading and then tell strongSwan to enable the plugins specified in the `enabledPlugins` option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)

## `services.strongswan.secrets`

A list of paths to IPSec secret files. These files will be included into the main ipsec.secrets file with the `include` directive. It is safer if these paths are absolute.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/ipsec-foo.secret"
]
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)

## `services.strongswan.setup`

A set of options for the ‘config setup’ section of the `ipsec.conf` file. Defines general configuration parameters.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cachecrls = "yes";
  strictcrlpolicy = "yes";
}
```

**Declared in:** [nixos/modules/services/networking/strongswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan.nix)
