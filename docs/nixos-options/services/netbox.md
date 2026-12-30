---
title: "services.netbox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.netbox"
license: "MIT"
options: 26
---

# services.netbox

## `services.netbox.enable`

Whether to enable Netbox, a DCIM and IPAM source of truth.

This module requires setting up a reverse proxy and has native support for nginx. Additionally, the NetBox project has example configurations for [nginx](https://github.com/netbox-community/netbox/blob/main/contrib/nginx.conf) and the [Apache httpd](https://github.com/netbox-community/netbox/blob/main/contrib/apache.conf) server.

The important change to make is to serve `/static` from `${config.services.netbox.settings.STATIC_ROOT}`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.package`

NetBox package to use.

**Type:** `package`

**Default:**

```nix
if lib.versionAtLeast config.system.stateVersion "26.11" then
  pkgs.netbox_4_7
else
  pkgs.netbox_4_5;
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.apiTokenPepperFiles`

Mapping of cryptographic pepper IDs to files containing the pepper values.

Peppers provide an additional secret input in hashing operations. They are required for v2 API tokens (NetBox 4.5+).

> **Note:** By default a random pepper will be created automatically at `/var/lib/netbox/pepper.1` and configured with pepper ID 1.

**Type:** `attribute set of path not in the Nix store`

**Default:**

```nix
{
  "1" = "${config.services.netbox.dataDir}/pepper.1";
}
```

**Example:**

```nix
{
  "1" = "/run/keys/netbox-pepper-old";
  "2" = "/run/keys/netbox-pepper-current";
}
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.bind`

IP and port or Unix domain socket path to bind the HTTP socket to.

> **Tip:** This setting will be passed to gunicorn's [--bind](https://gunicorn.org/reference/settings/#bind) flag.

**Type:** `string`

**Default:**

```nix
"unix:/run/netbox/netbox.sock"
```

**Example:**

```nix
"[::1]:8001"
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.dataDir`

Storage path of netbox.

**Type:** `string`

**Default:**

```nix
"/var/lib/netbox"
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.environmentFiles`

Environment files loaded into all NetBox services and consumable in [`services.netbox.extraConfig`](#servicesnetboxextraconfig).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.extraConfig`

Additional lines that are appended to `configuration.py`.

This option supports native Python code and can be used for reading secrets from files or the environment into configuration variables:

Possible options can be found in the [NetBox documentation](https://netboxlabs.com/docs/netbox/configuration/) or, for authentication purposes, in the [Python Social Auth](https://python-social-auth.readthedocs.io/en/latest/backends/index.html#) documentation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  from os import environ
  
  # https://python-social-auth.readthedocs.io/en/latest/backends/oidc.html
  # From the environment:
  SOCIAL_AUTH_OIDC_SECRET = environ.get("OIDC_CLIENT_SECRET")
  
  # From a file:
  with open("/run/keys/oidc-client-secret") as fd:
    SOCIAL_AUTH_OIDC_SECRET = fd.read().strip()
''
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.gunicorn.extraArgs`

Extra arguments passed the Gunicorn process that runs NetBox.

See <https://gunicorn.org/reference/settings/> for possible flags.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  workers = 9;
];
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.ldapConfigFile`

Path to the [LDAP configuration](https://netbox.readthedocs.io/en/stable/installation/6-ldap/#configuration) file, also known as `ldap_config.py`.

When set, will automatically load the `django-auth-ldap` plugin and configure [`services.netbox.settings.REMOTE_AUTH_BACKEND`](#servicesnetboxsettingsremote_auth_backend).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
''
  import ldap
  from django_auth_ldap.config import LDAPSearch, PosixGroupType
  
  AUTH_LDAP_SERVER_URI = "ldaps://ldap.example.com/"
  
  AUTH_LDAP_USER_SEARCH = LDAPSearch(
      "ou=accounts,ou=posix,dc=example,dc=com",
      ldap.SCOPE_SUBTREE,
      "(uid=%(user)s)",
  )
  
  AUTH_LDAP_GROUP_SEARCH = LDAPSearch(
      "ou=groups,ou=posix,dc=example,dc=com",
      ldap.SCOPE_SUBTREE,
      "(objectClass=posixGroup)",
  )
  AUTH_LDAP_GROUP_TYPE = PosixGroupType()
  
  # Mirror LDAP group assignments.
  AUTH_LDAP_MIRROR_GROUPS = True
  
  # For more granular permissions, we can map LDAP groups to Django groups.
  AUTH_LDAP_FIND_GROUP_PERMS = True
''
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.nginx.enable`

Whether to enable nginx and configure a virtual host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.nginx.hostname`

The hostname for which an nginx virtual host should be created.

> **Tip:** Customize the virtual host through `services.nginx.virtualHosts.${config.services.netbox.nginx.hostname}`.

**Type:** `string`

**Example:**

```nix
"netbox.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.plugins`

List of plugin packages to install.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
python3Packages: with python3Packages; [];
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.postgresql.createLocally`

Whether to enable and set up PostgreSQL locally.

This will automatically created a database and a local user, that can authenticate over Unix domain sockets with `SO_PEERCRED`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.redis.createLocally`

Whether to enable and set up a Redis database for NetBox locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.secretKeyFile`

Path to a file containing the [secret key](https://netboxlabs.com/docs/netbox/configuration/required-parameters/#secret_key).

The secret key is used for hashing passwords and signing HTTP cookies. It can be rotated without data loss; however all existing user sessions will be invalidated.

> **Note:** If unset, a random secret will be created automatically at `/var/lib/netbox/secret.key`.

**Type:** `null or path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings`

The main `configuration.py` to set up NetBox.

Can be used to define flat and nested key-value pairs. Check the\
[NetBox documentation](https://netboxlabs.com/docs/netbox/configuration/#configuration-file) for possible options.

> **Tip:** Use [`services.netbox.extraConfig`](#servicesnetboxextraconfig) to extend this file with Python code.

**Type:** `open submodule of attribute set of (Python value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.ALLOWED_HOSTS`

A list of valid fully-qualified domain names (FQDNs) and/or IP addresses that can be used to reach the NetBox service.

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.DATABASES`

Configuration for one or multiple [database](https://netbox.readthedocs.io/en/stable/configuration/required-parameters/#database) backends.

At least one database named `default` must be defined.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{
  default = {
    HOST = "/run/postgresql";
    NAME = "netbox";
    USER = "netbox";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.LOGGING`

[Logging configuration](https://netboxlabs.com/docs/netbox/configuration/system/#logging) based on the Python [`logging.config`](https://docs.python.org/3/library/logging.config.html) module.

**Type:** `attribute set of (Python value)`

**Default:**

```nix
{
  formatters = {
    precise = {
      format = "[%(levelname)s@%(name)s] %(message)s";
    };
  };
  handlers = {
    console = {
      class = "logging.StreamHandler";
      formatter = "precise";
    };
  };
  root = {
    handlers = [
      "console"
    ];
    level = "INFO";
  };
  version = 1;
}
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.MEDIA_ROOT`

Path where uploaded media is stored.

**Type:** `absolute path` (read only)

**Default:**

```nix
$${config.services.netbox.dataDir}/media
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.REDIS.caching.URL`

Redis database connection for caching.

> It is highly recommended to keep the task and cache databases separate. Using the same database number on the same Redis instance for both may result in queued background tasks being lost during cache flushing events.

<https://netboxlabs.com/docs/netbox/configuration/required-parameters/#redis>

**Type:** `string`

**Default:**

```nix
"unix://$\${config.services.redis.servers.netbox.unixSocket}?db=0"
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.REDIS.tasks.URL`

Redis database connection for queuing background tasks.

> It is highly recommended to keep the task and cache databases separate. Using the same database number on the same Redis instance for both may result in queued background tasks being lost during cache flushing events.

<https://netboxlabs.com/docs/netbox/configuration/required-parameters/#redis>

**Type:** `string`

**Default:**

```nix
unix://$${config.services.redis.servers.netbox.unixSocket}?db=0
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.REMOTE_AUTH_BACKEND`

One or multiple [backends](https://netbox.readthedocs.io/en/stable/configuration/remote-authentication/#remote_auth_backend) used for authenticating external users.

When multiple backends are specified, they are tried in order.

**Type:** `string or list of string`

**Default:**

```nix
if config.services.netbox.ldapConfigFile != null then
  "netbox.authentication.LDAPBackend"
else
  "netbox.authentication.RemoteUserBackend"
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.REPORTS_ROOT`

Path where generated reports are stored.

**Type:** `absolute path` (read only)

**Default:**

```nix
$${config.services.netbox.dataDir}/reports
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.SCRIPTS_ROOT`

Path where scripts are stored.

**Type:** `absolute path` (read only)

**Default:**

```nix
$${config.services.netbox.dataDir}/scripts
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)

## `services.netbox.settings.STATIC_ROOT`

Path to the collected static assets, served below `/static/`.

**Type:** `absolute path` (read only)

**Default:**

```nix
$${config.services.netbox.dataDir}/static/
```

**Declared in:** [nixos/modules/services/web-apps/netbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/netbox.nix)
