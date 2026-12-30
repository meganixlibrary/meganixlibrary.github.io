---
title: "services.opkssh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opkssh"
license: "MIT"
options: 12
---

# services.opkssh

## `services.opkssh.enable`

Whether to enable OpenID Connect SSH authentication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.package`

The opkssh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opkssh
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.authorizations`

User authorization mappings

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
# This example refers to values in the providers example
# adjust your expressions as necessary
[
  {
    user = "alice";
    principal = "alice@gmail.com";
    inherit (config.services.opkssh.providers.google) issuer;
  }
  {
    user = "bob";
    principal = "repo:NixOs/nixpkgs:environment:production";
    inherit (config.services.opkssh.providers.github) issuer;
  }
];
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.authorizations.*.issuer`

Issuer URI

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.authorizations.*.principal`

Principal identifier (email, repo, etc.)

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.authorizations.*.user`

Linux user to authorize

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.group`

System group for opkssh

**Type:** `string`

**Default:**

```nix
"opksshuser"
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.providers`

OpenID Connect providers configuration

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  github = {
    clientId = "github";
    issuer = "https://token.actions.githubusercontent.com";
    lifetime = "oidc";
  };
  google = {
    clientId = "206584157355-7cbe4s640tvm7naoludob4ut1emii7sf.apps.googleusercontent.com";
    issuer = "https://accounts.google.com";
    lifetime = "24h";
  };
  microsoft = {
    clientId = "096ce0a3-5e72-4da8-9c86-12924b294a01";
    issuer = "https://login.microsoftonline.com/9188040d-6c67-4c5b-b112-36a304b66dad/v2.0";
    lifetime = "24h";
  };
}
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.providers.<name>.clientId`

OAuth client ID

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.providers.<name>.issuer`

Issuer URI

**Type:** `string`

**Example:**

```nix
"https://accounts.google.com"
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.providers.<name>.lifetime`

Token lifetime

**Type:** `one of "12h", "24h", "48h", "1week", "oidc", "oidc-refreshed"`

**Default:**

```nix
"24h"
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)

## `services.opkssh.user`

System user for running opkssh

**Type:** `string`

**Default:**

```nix
"opksshuser"
```

**Declared in:** [nixos/modules/services/networking/opkssh/opkssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/opkssh/opkssh.nix)
