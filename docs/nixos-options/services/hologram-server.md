---
title: "services.hologram-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hologram-server"
license: "MIT"
options: 15
---

# services.hologram-server

## `services.hologram-server.enable`

Whether to enable the Hologram server for AWS instance credentials

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.enableLdapRoles`

Whether to assign user roles based on the user's LDAP group memberships

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.awsAccount`

AWS account number

**Type:** `string`

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.awsDefaultRole`

AWS default role

**Type:** `string`

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.cacheTimeoutSeconds`

How often (in seconds) to refresh the LDAP cache

**Type:** `signed integer`

**Default:**

```nix
3600
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.groupClassAttr`

The objectclass attribute to search for groups when enableLdapRoles is true

**Type:** `string`

**Default:**

```nix
"groupOfNames"
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.ldapBaseDN`

The base DN for your Hologram users

**Type:** `string`

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.ldapBindDN`

DN of account to use to query the LDAP server

**Type:** `string`

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.ldapBindPassword`

Password of account to use to query the LDAP server

**Type:** `string`

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.ldapHost`

Address of the LDAP server to use

**Type:** `string`

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.ldapInsecure`

Whether to connect to LDAP over SSL or not

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.ldapUserAttr`

The LDAP attribute for usernames

**Type:** `string`

**Default:**

```nix
"cn"
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.listenAddress`

Address and port to listen on

**Type:** `string`

**Default:**

```nix
"0.0.0.0:3100"
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.roleAttr`

Which LDAP group attribute to search for authorized role ARNs

**Type:** `string`

**Default:**

```nix
"businessCategory"
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)

## `services.hologram-server.statsAddress`

Address of statsd server

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/security/hologram-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-server.nix)
