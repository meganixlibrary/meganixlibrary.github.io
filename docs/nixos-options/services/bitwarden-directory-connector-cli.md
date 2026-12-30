---
title: "services.bitwarden-directory-connector-cli"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bitwarden-directory-connector-cli"
license: "MIT"
options: 36
---

# services.bitwarden-directory-connector-cli

## `services.bitwarden-directory-connector-cli.enable`

Whether to enable Bitwarden Directory Connector.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.package`

The bitwarden-directory-connector-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bitwarden-directory-connector-cli
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.domain`

The domain the Bitwarden/Vaultwarden is accessible on.

**Type:** `string`

**Example:**

```nix
"https://vaultwarden.example.com"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.interval`

The interval when to run the connector. This uses systemd's OnCalendar syntax.

**Type:** `string`

**Default:**

```nix
"*:0,15,30,45"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap`

Options to configure the LDAP connection. If you used the desktop application to test the configuration you can find the settings by searching for `ldap` in `~/.config/Bitwarden\ Directory\ Connector/data.json`.

**Type:** `open submodule of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.ad`

Whether the LDAP Server is an Active Directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.hostname`

The host the LDAP is accessible on.

**Type:** `string`

**Example:**

```nix
"ldap.example.com"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.pagedSearch`

Whether the LDAP server paginates search results.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.port`

Port LDAP is accessible on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
389
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.rootPath`

Root path for LDAP.

**Type:** `string`

**Example:**

```nix
"dc=example,dc=com"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.ssl`

Whether to use TLS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.startTls`

Whether to use STARTTLS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.ldap.username`

The user to authenticate as.

**Type:** `string`

**Example:**

```nix
"cn=admin,dc=example,dc=com"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.secrets.bitwarden.client_path_id`

Path to file that contains Client ID.

**Type:** `string`

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.secrets.bitwarden.client_path_secret`

Path to file that contains Client Secret.

**Type:** `string`

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.secrets.ldap`

Path to file that contains LDAP password for user in {option}\`ldap.username

**Type:** `string`

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync`

Options to configure what gets synced. If you used the desktop application to test the configuration you can find the settings by searching for `sync` in `~/.config/Bitwarden\ Directory\ Connector/data.json`.

**Type:** `open submodule of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.creationDateAttribute`

Attribute that lists a user's creation date.

**Type:** `string`

**Example:**

```nix
"whenCreated"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.emailPrefixAttribute`

The attribute that contains the users username.

**Type:** `string`

**Example:**

```nix
"accountName"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.emailSuffix`

Suffix for the email, normally @example.com.

**Type:** `string`

**Example:**

```nix
"@example.com"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.groupFilter`

LDAP filter for groups.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"(cn=sales)"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.groupNameAttribute`

Attribute for a name of group.

**Type:** `string`

**Default:**

```nix
"cn"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.groupObjectClass`

A class that groups will have.

**Type:** `string`

**Default:**

```nix
"groupOfNames"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.groupPath`

Group directory, relative to root.

**Type:** `string`

**Default:**

```nix
"ou=groups"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.groups`

Whether to sync ldap groups into BitWarden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.largeImport`

Enable if you are syncing more than 2000 users/groups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.memberAttribute`

Attribute that lists members in a LDAP group.

**Type:** `string`

**Example:**

```nix
"uniqueMember"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.overwriteExisting`

Remove and re-add users/groups, See <https://bitwarden.com/help/user-group-filters/#overwriting-syncs> for more details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.removeDisabled`

Remove users from bitwarden groups if no longer in the ldap group.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.useEmailPrefixSuffix`

If a user has no email address, combine a username prefix with a suffix value to form an email.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.userEmailAttribute`

Attribute for a users email.

**Type:** `string`

**Default:**

```nix
"mail"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.userFilter`

LDAP filter for users.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"(memberOf=cn=sales,ou=groups,dc=example,dc=com)"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.userObjectClass`

Class that users must have.

**Type:** `string`

**Default:**

```nix
"inetOrgPerson"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.userPath`

User directory, relative to root.

**Type:** `string`

**Default:**

```nix
"ou=users"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.sync.users`

Sync users.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)

## `services.bitwarden-directory-connector-cli.user`

User to run the program.

**Type:** `string`

**Default:**

```nix
"bwdc"
```

**Declared in:** [nixos/modules/services/security/bitwarden-directory-connector-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/bitwarden-directory-connector-cli.nix)
