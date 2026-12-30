---
title: "services.dependency-track"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dependency-track"
license: "MIT"
options: 40
---

# services.dependency-track

## `services.dependency-track.enable`

Whether to enable dependency-track.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.package`

The dependency-track package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dependency-track
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.database.createLocally`

Whether a database should be automatically created on the local host. Set this to false if you plan on provisioning a local database yourself.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.database.databaseName`

Database name to use when connecting to an external or manually provisioned database; has no effect when a local database is automatically provisioned.

To use this with a local database, set [`services.dependency-track.database.createLocally`](#servicesdependency-trackdatabasecreatelocally) to `false` and create the database and user.

**Type:** `string`

**Default:**

```nix
"dependency-track"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.database.passwordFile`

The path to a file containing the database password.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/db_password"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.database.type`

`h2` database is not recommended for a production setup. `postgresql` this settings it recommended for production setups. `manual` the module doesn't handle database settings.

**Type:** `one of "h2", "postgresql", "manual"`

**Default:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.database.username`

Username to use when connecting to an external or manually provisioned database; has no effect when a local database is automatically provisioned.

To use this with a local database, set [`services.dependency-track.database.createLocally`](#servicesdependency-trackdatabasecreatelocally) to `false` and create the database and user.

**Type:** `string`

**Default:**

```nix
"dependency-track"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.frontend.baseUrl`

The base URL of the API server.

NOTE:

- This URL must be reachable by the browsers of your users.
- The frontend container itself does NOT communicate with the API server directly, it just serves static files.
- When deploying to dedicated servers, please use the external IP or domain of the API server.

**Type:** `string`

**Default:**

```nix
lib.optionalString config.services.dependency-track.nginx.enable "${
  if sslEnabled then "https" else "http"
}://${config.services.dependency-track.nginx.domain}";
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.javaArgs`

Java options passed to JVM. Configuring this is usually not necessary, but for small systems it can be useful to tweak the JVM heap size.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "-Xmx16G" ] 
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.ldap.bindPasswordFile`

The path to a file containing the LDAP bind password.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/ldap_bind_password"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.logLevel`

Log level for dependency-track

**Type:** `one of "INFO", "WARN", "ERROR", "DEBUG", "TRACE"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.nginx.enable`

Whether to set up an nginx virtual host.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.nginx.domain`

The domain name under which to set up the virtual host.

**Type:** `string`

**Example:**

```nix
"dtrack.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.enable`

Whether to enable oidc support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.clientId`

Defines the client ID for OpenID Connect.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.flow`

Specifies the OpenID Connect flow to use. Values other than "implicit" will result in the Code+PKCE flow to be used. Usage of the implicit flow is strongly discouraged, but may be necessary when the IdP of choice does not support the Code+PKCE flow. See also:

- <https://oauth.net/2/grant-types/implicit/>
- <https://oauth.net/2/pkce/>

**Type:** `one of "code", "implicit"`

**Default:**

```nix
"code"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.issuer`

Defines the issuer URL to be used for OpenID Connect. See alpine.oidc.issuer property of the API server.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.loginButtonText`

Defines the scopes to request for OpenID Connect. See also: <https://openid.net/specs/openid-connect-basic-1_0.html#Scopes>

**Type:** `string`

**Default:**

```nix
"Login with OpenID Connect"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.scope`

Defines the scopes to request for OpenID Connect. See also: <https://openid.net/specs/openid-connect-basic-1_0.html#Scopes>

**Type:** `string`

**Default:**

```nix
"openid profile email"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.teamSynchronization`

This option will ensure that team memberships for OpenID Connect users are dynamic and synchronized with membership of OpenID Connect groups or assigned roles. When a team is mapped to an OpenID Connect group, all local OpenID Connect users will automatically be assigned to the team if they are a member of the group the team is mapped to. If the user is later removed from the OpenID Connect group, they will also be removed from the team. This option provides the ability to dynamically control user permissions via the identity provider. Note that team synchronization is only performed during user provisioning and after successful authentication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.teams.claim`

Defines the name of the claim that contains group memberships or role assignments in the provider's userinfo endpoint. The claim must be an array of strings. Most public identity providers do not support group or role management. When using a customizable / on-demand hosted identity provider, name, content, and inclusion in the userinfo endpoint will most likely need to be configured.

**Type:** `string`

**Default:**

```nix
"groups"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.teams.default`

Defines one or more team names that auto-provisioned OIDC users shall be added to. Multiple team names may be provided as comma-separated list.

Has no effect when [`services.dependency-track.oidc.userProvisioning`](#servicesdependency-trackoidcuserprovisioning)=false, or [`services.dependency-track.oidc.teamSynchronization`](#servicesdependency-trackoidcteamsynchronization)=true.

**Type:** `null or strings concatenated with ","`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.userProvisioning`

Specifies if mapped OpenID Connect accounts are automatically created upon successful authentication. When a user logs in with a valid access token but an account has not been previously provisioned, an authentication failure will be returned. This allows admins to control specifically which OpenID Connect users can access the system and which users cannot. When this value is set to true, a local OpenID Connect user will be created and mapped to the OpenID Connect account automatically. This automatic provisioning only affects authentication, not authorization.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.oidc.usernameClaim`

Defines the name of the claim that contains the username in the provider's userinfo endpoint. Common claims are "name", "username", "preferred_username" or "nickname". See also: <https://openid.net/specs/openid-connect-core-1_0.html#UserInfoResponse>

**Type:** `string`

**Default:**

```nix
"name"
```

**Example:**

```nix
"preferred_username"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.port`

On which port dependency-track should listen for new HTTP connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings`

See <https://docs.dependencytrack.org/getting-started/configuration/#default-configuration> for possible options

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.data.directory"`

Defines the path to the data directory. This directory will hold logs, keys, and any database or index files along with application-specific files or directories.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/dependency-track"
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.database.driver"`

Specifies the JDBC driver class to use.

**Type:** `one of "org.h2.Driver", "org.postgresql.Driver", "com.microsoft.sqlserver.jdbc.SQLServerDriver", "com.mysql.cj.jdbc.Driver"`

**Default:**

```nix
if config.services.dependency-track.database.type == "h2" then "org.h2.Driver"
else if config.services.dependency-track.database.type == "postgresql" then "org.postgresql.Driver"
else null;
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.database.mode"`

Defines the database mode of operation. Valid choices are: 'server', 'embedded', and 'external'. In server mode, the database will listen for connections from remote hosts. In embedded mode, the system will be more secure and slightly faster. External mode should be used when utilizing an external database server (i.e. mysql, postgresql, etc).

**Type:** `one of "server", "embedded", "external"`

**Default:**

```nix
if config.services.dependency-track.database.type == "h2" then "embedded"
else if config.services.dependency-track.database.type == "postgresql" then "external"
else null
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.database.url"`

Specifies the JDBC URL to use when connecting to the database.

**Type:** `string`

**Default:**

```nix
if config.services.dependency-track.database.type == "h2" then "jdbc:h2:/var/lib/dependency-track/db"
  else if config.services.dependency-track.database.type == "postgresql" then "jdbc:postgresql:${config.services.dependency-track.database.name}?socketFactory=org.newsclub.net.unix.AFUNIXSocketFactory$FactoryArg&socketFactoryArg=/run/postgresql/.s.PGSQL.5432"
  else null
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.database.username"`

Specifies the username to use when authenticating to the database.

**Type:** `string`

**Default:**

```nix
if config.services.dependency-track.database.createLocally then "dependency-track"
else config.services.dependency-track.database.username
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.ldap.enabled"`

Defines if LDAP will be used for user authentication. If enabled, alpine.ldap.\* properties should be set accordingly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.client.id"`

Defines the client ID to be used for OpenID Connect. The client ID should be the same as the one configured for the frontend, and will only be used to validate ID tokens.

**Type:** `string`

**Default:**

```nix
config.services.dependency-track.oidc.clientId
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.enabled"`

Defines if OpenID Connect will be used for user authentication. If enabled, alpine.oidc.\* properties should be set accordingly.

**Type:** `boolean`

**Default:**

```nix
config.services.dependency-track.oidc.enable
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.issuer"`

Defines the issuer URL to be used for OpenID Connect. This issuer MUST support provider configuration via the /.well-known/openid-configuration endpoint. See also:

- <https://openid.net/specs/openid-connect-discovery-1_0.html#ProviderMetadata>
- <https://openid.net/specs/openid-connect-discovery-1_0.html#ProviderConfig>

**Type:** `string`

**Default:**

```nix
config.services.dependency-track.oidc.issuer
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.team.synchronization"`

This option will ensure that team memberships for OpenID Connect users are dynamic and synchronized with membership of OpenID Connect groups or assigned roles. When a team is mapped to an OpenID Connect group, all local OpenID Connect users will automatically be assigned to the team if they are a member of the group the team is mapped to. If the user is later removed from the OpenID Connect group, they will also be removed from the team. This option provides the ability to dynamically control user permissions via the identity provider. Note that team synchronization is only performed during user provisioning and after successful authentication.

**Type:** `boolean`

**Default:**

```nix
config.services.dependency-track.oidc.teamSynchronization
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.teams.claim"`

Defines the name of the claim that contains group memberships or role assignments in the provider's userinfo endpoint. The claim must be an array of strings. Most public identity providers do not support group or role management. When using a customizable / on-demand hosted identity provider, name, content, and inclusion in the userinfo endpoint will most likely need to be configured.

**Type:** `string`

**Default:**

```nix
config.services.dependency-track.oidc.teams.claim
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.teams.default"`

Defines one or more team names that auto-provisioned OIDC users shall be added to. Multiple team names may be provided as comma-separated list.

Has no effect when [`services.dependency-track.oidc.userProvisioning`](#servicesdependency-trackoidcuserprovisioning)=false, or [`services.dependency-track.oidc.teamSynchronization`](#servicesdependency-trackoidcteamsynchronization)=true.

**Type:** `null or strings concatenated with ","`

**Default:**

```nix
config.services.dependency-track.oidc.teams.default
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.user.provisioning"`

Specifies if mapped OpenID Connect accounts are automatically created upon successful authentication. When a user logs in with a valid access token but an account has not been previously provisioned, an authentication failure will be returned. This allows admins to control specifically which OpenID Connect users can access the system and which users cannot. When this value is set to true, a local OpenID Connect user will be created and mapped to the OpenID Connect account automatically. This automatic provisioning only affects authentication, not authorization.

**Type:** `boolean`

**Default:**

```nix
config.services.dependency-track.oidc.userProvisioning
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)

## `services.dependency-track.settings."alpine.oidc.username.claim"`

Defines the name of the claim that contains the username in the provider's userinfo endpoint. Common claims are "name", "username", "preferred_username" or "nickname". See also: <https://openid.net/specs/openid-connect-core-1_0.html#UserInfoResponse>

**Type:** `string`

**Default:**

```nix
config.services.dependency-track.oidc.usernameClaim
```

**Declared in:** [nixos/modules/services/web-apps/dependency-track.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dependency-track.nix)
