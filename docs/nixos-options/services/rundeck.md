---
title: "services.rundeck"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rundeck"
license: "MIT"
options: 29
---

# services.rundeck

## `services.rundeck.enable`

Whether to enable Rundeck service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.package`

The rundeck package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rundeck
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.aclPolicies`

ACL policies for Rundeck, where the attribute name is the filename and the value is the policy content

**Type:** `attribute set of string`

**Default:**

```nix
{
  "admin.aclpolicy" = ''
    description: Admin, all access.
    context:
      project: '.*'
    for:
      resource:
        - allow: '*'
      adhoc:
        - allow: '*'
      job:
        - allow: '*'
      node:
        - allow: '*'
      runner:
        - allow: '*'
    by:
      group: admin
    
    ---
    
    description: Admin, all access.
    context:
      application: 'rundeck'
    for:
      resource:
        - allow: '*'
      project:
        - allow: '*'
      project_acl:
        - allow: '*'
      storage:
        - allow: '*'
    by:
      group: admin
  '';
}
```

**Example:**

```nix
{
  "admin.aclpolicy" = ''
    description: Admin access for administrators
    context:
      project: '.*'
    for:
      resource:
        - allow: '*'
      job:
        - allow: '*'
      node:
        - allow: '*'
    by:
      group: admin
    ---
    description: Admin access in application scope
    context:
      application: 'rundeck'
    for:
      resource:
        - allow: '*'
      project:
        - allow: '*'
    by:
      group: admin
  '';
}
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.adminPasswordFile`

Path to a file containing the admin password

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/rundeck-admin-password"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.adminUser`

Username for the Rundeck admin user

**Type:** `string`

**Default:**

```nix
"admin"
```

**Example:**

```nix
"rundeck-admin"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.configDir`

Directory for Rundeck configuration files

**Type:** `absolute path`

**Default:**

```nix
"/etc/rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.dataDir`

Directory for Rundeck runtime data (RDECK_BASE)

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.database.host`

Database host

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.database.name`

Database name

**Type:** `string`

**Default:**

```nix
"rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.database.passwordFile`

Path to a file containing the database password

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/rundeck-db-password"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.database.port`

Database port (defaults: PostgreSQL: 5432, MySQL: 3306)

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.rundeck.database.type == "postgresql" then
  5432
else if config.services.rundeck.database.type == "mysql" then
  3306
else
  null
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.database.type`

Database type to use (h2, postgresql, or mysql)

**Type:** `one of "h2", "postgresql", "mysql"`

**Default:**

```nix
"h2"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.database.username`

Database username

**Type:** `string`

**Default:**

```nix
"rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.frameworkSettings`

Configuration written to `framework.properties`. See <https://docs.rundeck.com/docs/administration/configuration/config-file-reference.html> for available options.

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "framework.ssh.timeout" = "120";
  "framework.ssh.user" = "deploy";
}
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.group`

Group account under which Rundeck runs

**Type:** `string`

**Default:**

```nix
"rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.javaOpts`

Additional Java options for Rundeck

**Type:** `list of string`

**Default:**

```nix
[
  "-Xmx1024m"
  "-Xms256m"
  "-XX:MaxMetaspaceSize=256m"
  "-server"
]
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.openFirewall`

Whether to open the Rundeck port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.serverHostname`

Hostname for the Rundeck server

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.serverPort`

Port on which Rundeck will listen

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4440
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.serverURL`

Complete Grails server URL

**Type:** `string`

**Default:**

`<scheme>://<serverHostname>:<port>`, where scheme is `https` when\
`ssl.enable` else `http`, and port is `ssl.port` when `ssl.enable`\
else `serverPort`.

**Example:**

```nix
"https://myhost:4443/rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.serverUUID`

UUID for the Rundeck server (automatically generated if not specified)

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.settings`

Configuration written to `rundeck-config.properties`. See <https://docs.rundeck.com/docs/administration/configuration/config-file-reference.html> for available options.

Secrets must not be set here, as this ends up world-readable in the Nix store. Use the dedicated `*File` options instead.

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "rundeck.feature.repository.enabled" = "true";
  "rundeck.projectsStorageType" = "db";
  "rundeck.gui.title" = "My Rundeck Instance";
  "rdeck.security.useHMacRequestTokens" = "true";
  "rundeck.web.jetty.servlet.MaxFormKeys" = "2000";
}
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.sshKeyType`

Type of SSH key to generate (rsa for compatibility, ed25519 for better security)

**Type:** `one of "rsa", "ed25519"`

**Default:**

```nix
"rsa"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.ssl.enable`

Whether to enable SSL support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.ssl.keyStore`

Path to the keystore containing the SSL certificate

**Type:** `absolute path`

**Example:**

```nix
"/etc/rundeck/ssl/keystore"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.ssl.keyStorePasswordFile`

Path to a file containing the SSL keystore password

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/rundeck-keystore-password"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.ssl.port`

Port on which Rundeck will listen for HTTPS when ssl.enable is true

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4443
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.startTimeout`

Timeout in seconds before systemd considers the service startup as failed

**Type:** `signed integer`

**Default:**

```nix
180
```

**Example:**

```nix
120
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)

## `services.rundeck.user`

User account under which Rundeck runs

**Type:** `string`

**Default:**

```nix
"rundeck"
```

**Declared in:** [nixos/modules/services/web-apps/rundeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rundeck.nix)
