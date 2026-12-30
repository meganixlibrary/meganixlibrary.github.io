---
title: "services.filesender"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.filesender"
license: "MIT"
options: 29
---

# services.filesender

## `services.filesender.enable`

Whether to enable FileSender.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.package`

The filesender package to use.

**Type:** `package`

**Default:**

```nix
pkgs.filesender
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.backend`

FileSender authentication backend.

Note that `saml` requires an external SimpleSAMLphp installation, which is not provided by this module and `fake` is for testing only.

**Type:** `one of "fake", "header", "oidc", "saml", "shibboleth"`

**Default:**

```nix
"oidc"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.clientID`

OIDC client ID.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.clientSecretFile`

File containing the OIDC client secret.

Use a runtime path such as /run/keys/... so the secret is not copied into the Nix store.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/filesender-oidc-client-secret"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.emailAttribute`

Name of the claim that contains the user's email address.

**Type:** `string`

**Default:**

```nix
"email"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.groupsClaim`

Name of the claim that contains the user's groups.

**Type:** `string`

**Default:**

```nix
"groups"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.idpAttribute`

IdP identification for audit/statistics.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.issuer`

OIDC issuer URL.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://login.example.com/realms/yourrealm"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.nameAttribute`

Name of the claim that contains the user's full name.

**Type:** `string`

**Default:**

```nix
"name"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.requiredGroups`

List of group names that users must belong to in order to access FileSender.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.scopes`

OIDC scopes to request during authentication. This allows customization of the information requested from the identity provider.

**Type:** `list of string`

**Default:**

```nix
[
  "openid"
  "profile"
  "email"
]
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.auth.oidc.uidAttribute`

Name of the claim that contains the user's unique identifier.

**Type:** `string`

**Default:**

```nix
"sub"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.configureNginx`

Configure nginx as a reverse proxy for FileSender.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.database.createLocally`

Create the PostgreSQL database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.database.hostname`

Database hostname.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"filesender"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.database.passwordFile`

A file containing the password corresponding to [`services.filesender.database.user`](#servicesfilesenderdatabaseuser).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/filesender-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.database.port`

Database port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"filesender"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.localDomain`

The domain serving your FileSender instance.

**Type:** `string`

**Example:**

```nix
"filesender.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.poolSettings`

Options for FileSender's PHP pool.

See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "dynamic";
  "pm.max_children" = "32";
  "pm.max_requests" = "500";
  "pm.max_spare_servers" = "4";
  "pm.min_spare_servers" = "2";
  "pm.start_servers" = "2";
}
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.settings`

Configuration options used by FileSender.

See <https://docs.filesender.org/filesender/v3.0/admin/configuration/> for available options.

**Type:** `open submodule of (PHP value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.settings.admin`

UIDs (as per the configured saml_uid_attribute) of FileSender administrators. Accounts with these UIDs can access the Admin page through the web UI.

**Type:** `strings concatenated with ","`

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.settings.admin_email`

Email address of FileSender administrator(s). Emails regarding disk full etc. are sent here. You should use a role-address here.

**Type:** `strings concatenated with ","`

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.settings.log_facilities`

Defines where FileSender logging is sent.

You can sent logging to a file, to syslog or to the default PHP log facility (as configured through your webserver's PHP module).

The directive takes an array of one or more logging targets. Logging can be sent to multiple targets simultaneously, each a list containing the name of the logging target and a number of attributes which vary per log target.

**Type:** `PHP value`

**Default:**

```nix
[
  {
    type = "error_log";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.settings.site_url`

Site URL. Used in emails, to build URLs for logging in, logging out, build URL for upload endpoint for web workers, to include scripts etc.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.settings.storage_filesystem_path`

FileSender storage root.

When using a storage-type filesystem, this is the absolute path to the file system where uploaded files are stored until they expire.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)

## `services.filesender.user`

User under which filesender runs.

**Type:** `string`

**Default:**

```nix
"filesender"
```

**Declared in:** [nixos/modules/services/web-apps/filesender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filesender.nix)
