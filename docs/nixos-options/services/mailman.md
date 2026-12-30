---
title: "services.mailman"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mailman"
license: "MIT"
options: 28
---

# services.mailman

## `services.mailman.enable`

Enable Mailman on this host. Requires an active MTA on the host (e.g. Postfix).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.enablePostfix`

Enable Postfix integration. Requires an active Postfix installation.

If you want to use another MTA, set this option to false and configure settings in services.mailman.settings.mta.

Refer to the Mailman manual for more info.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.packageSet`

The mailmanPackages package to use.

**Type:** `attribute set`

**Default:**

```nix
pkgs.mailmanPackages
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.hyperkitty.enable`

Whether to enable the Hyperkitty archiver for Mailman.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.hyperkitty.baseUrl`

Where can Mailman connect to Hyperkitty's internal API, preferably on localhost?

**Type:** `string`

**Default:**

```nix
"http://localhost:18507/archives/"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.enable`

Whether to enable LDAP auth.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.attrMap.email`

LDAP-attribute that corresponds to the `email`-attribute in mailman.

**Type:** `string`

**Default:**

```nix
"mail"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.attrMap.firstName`

LDAP-attribute that corresponds to the `firstName`-attribute in mailman.

**Type:** `string`

**Default:**

```nix
"givenName"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.attrMap.lastName`

LDAP-attribute that corresponds to the `lastName`-attribute in mailman.

**Type:** `string`

**Default:**

```nix
"sn"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.attrMap.username`

LDAP-attribute that corresponds to the `username`-attribute in mailman.

**Type:** `string`

**Default:**

```nix
"uid"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.bindDn`

Service account to bind against.

**Type:** `string`

**Example:**

```nix
"cn=root,dc=nixos,dc=org"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.bindPasswordFile`

Path to the file containing the bind password of the service account defined by [`services.mailman.ldap.bindDn`](#servicesmailmanldapbinddn).

**Type:** `string`

**Example:**

```nix
"/run/secrets/ldap-bind"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.groupSearch.ou`

Organizational unit to look up a group.

**Type:** `string`

**Example:**

```nix
"ou=groups,dc=nixos,dc=org"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.groupSearch.query`

Query to find a group associated to a user in the LDAP database.

**Type:** `string`

**Example:**

```nix
"(objectClass=groupOfNames)"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.groupSearch.type`

Type of group to perform a group search against.

**Type:** `one of "posixGroup", "groupOfNames", "memberDNGroup", "nestedMemberDNGroup", "nestedGroupOfNames", "groupOfUniqueNames", "nestedGroupOfUniqueNames", "activeDirectoryGroup", "nestedActiveDirectoryGroup", "organizationalRoleGroup", "nestedOrganizationalRoleGroup"`

**Default:**

```nix
"posixGroup"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.serverUri`

LDAP host to connect against.

**Type:** `string`

**Example:**

```nix
"ldaps://ldap.host"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.superUserGroup`

Group where a user must be a member of to gain superuser rights.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"cn=admin,ou=groups,dc=nixos,dc=org"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.userSearch.ou`

Organizational unit to look up a user.

**Type:** `string`

**Example:**

```nix
"ou=users,dc=nixos,dc=org"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.ldap.userSearch.query`

Query to find a user in the LDAP database.

**Type:** `string`

**Example:**

```nix
"(&(objectClass=inetOrgPerson)(|(uid=%(user)s)(mail=%(user)s)))"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.restApiPassFile`

Path to the file containing the value for `MAILMAN_REST_API_PASS`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.serve.enable`

Whether to enable automatic nginx and uwsgi setup for mailman-web.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.serve.uwsgiSettings`

Extra configuration to merge into uwsgi config.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  uwsgi = {
    buffer-size = 8192;
  };
}
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.serve.virtualRoot`

Path to mount the mailman-web django application on.

**Type:** `string`

**Default:**

```nix
"/"
```

**Example:**

```nix
/lists
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.settings`

Settings for mailman.cfg

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.siteOwner`

Certain messages that must be delivered to a human, but which can't be delivered to a list owner (e.g. a bounce from a list owner), will be sent to this address. It should point to a human.

**Type:** `string`

**Example:**

```nix
"postmaster@example.org"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.webHosts`

The list of hostnames and/or IP addresses from which the Mailman Web UI will accept requests. By default, "localhost" and "127.0.0.1" are enabled. All additional names under which your web server accepts requests for the UI must be listed here or incoming requests will be rejected.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.webSettings`

Overrides for the default mailman-web Django settings.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)

## `services.mailman.webUser`

User to run mailman-web as

**Type:** `string`

**Default:**

```nix
"mailman-web"
```

**Declared in:** [nixos/modules/services/mail/mailman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailman.nix)
