---
title: "services.portunus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.portunus"
license: "MIT"
options: 21
---

# services.portunus

## `services.portunus.enable`

Whether to enable Portunus, a self-contained user/group management and authentication service for LDAP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.package`

The portunus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.portunus
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.dex.enable`

Whether to enable Dex ldap connector.

To activate dex, first a search user must be created in the Portunus web ui and then the password must to be set as the `DEX_SEARCH_USER_PASSWORD` environment variable in the [`services.dex.environmentFile`](dex.md#servicesdexenvironmentfile) setting .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.dex.oidcClients`

List of OIDC clients.

The OIDC secret must be set as the `DEX_CLIENT_${id}` environment variable in the [`services.dex.environmentFile`](dex.md#servicesdexenvironmentfile) setting.

> **Note:** Make sure the id only contains characters that are allowed in an environment variable name, e.g. no -.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    id = "service";
    redirectURIs = [
      "https://example.com/client/oidc/callback"
    ];
  }
]
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.dex.oidcClients.*.callbackURL`

URL where the OIDC client should redirect (deprecated, use redirectURIs)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.dex.oidcClients.*.id`

ID of the OIDC client

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.dex.oidcClients.*.redirectURIs`

URLs where the OIDC client should redirect

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.dex.port`

Port where dex should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5556
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.domain`

Subdomain which gets reverse proxied to Portunus webserver.

**Type:** `string`

**Example:**

```nix
"sso.example.com"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.group`

Group account under which Portunus runs its webserver.

**Type:** `string`

**Default:**

```nix
"portunus"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.ldap.package`

The openldap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openldap
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.ldap.group`

Group account under which Portunus runs its LDAP server.

**Type:** `string`

**Default:**

```nix
"openldap"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.ldap.searchUserName`

The login name of the search user. This user account must be configured in Portunus either manually or via seeding.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.ldap.suffix`

The DN of the topmost entry in your LDAP directory. Please refer to the Portunus documentation for more information on how this impacts the structure of the LDAP directory.

**Type:** `string`

**Example:**

```nix
"dc=example,dc=org"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.ldap.tls`

Whether to enable LDAPS protocol. This also adds two entries to the `/etc/hosts` file to point [`services.portunus.domain`](#servicesportunusdomain) to localhost, so that CLIs and programs can use ldaps protocol and verify the certificate without opening the firewall port for the protocol.

This requires a TLS certificate for [`services.portunus.domain`](#servicesportunusdomain) to be configured via [`security.acme.certs`](../security/acme.md#securityacmecerts).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.ldap.user`

User account under which Portunus runs its LDAP server.

**Type:** `string`

**Default:**

```nix
"openldap"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.port`

Port where the Portunus webserver should listen on.

This must be put behind a TLS-capable reverse proxy because Portunus only listens on localhost.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.seedPath`

Path to a portunus seed file in json format. See <https://github.com/majewsky/portunus#seeding-users-and-groups-from-static-configuration> for available options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.seedSettings`

Seed settings for users and groups. See upstream for format <https://github.com/majewsky/portunus#seeding-users-and-groups-from-static-configuration>

**Type:** `null or (attribute set of list of attribute set of anything)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.stateDir`

Path where Portunus stores its state.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/portunus"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)

## `services.portunus.user`

User account under which Portunus runs its webserver.

**Type:** `string`

**Default:**

```nix
"portunus"
```

**Declared in:** [nixos/modules/services/misc/portunus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/portunus.nix)
