---
title: "services.icingaweb2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.icingaweb2"
license: "MIT"
options: 33
---

# services.icingaweb2

## `services.icingaweb2.enable`

Whether to enable the icingaweb2 web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.authentications`

authentication.ini contents. Will automatically be converted to a .ini file.

If the value is null, no authentication.ini is created and you can modify it manually (e.g. via the web interface).

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  icingaweb = {
    backend = "db";
    resource = "icingaweb_db";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.generalConfig`

config.ini contents. Will automatically be converted to a .ini file. If you don't set global.module_path, the module will take care of it.

If the value is null, no config.ini is created and you can modify it manually (e.g. via the web interface). Note that you need to update module_path manually.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  general = {
    config_resource = "icingaweb_db";
    showStacktraces = 1;
  };
  logging = {
    level = "CRITICAL";
    log = "syslog";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.groupBackends`

groups.ini contents. Will automatically be converted to a .ini file.

If the value is null, no groups.ini is created and you can modify it manually (e.g. via the web interface).

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  icingaweb = {
    backend = "db";
    resource = "icingaweb_db";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.libraryPaths`

Libraries to add to the Icingaweb2 library path. The name of the attribute is the name of the library, the value is the package to add.

**Type:** `attribute set of package`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.modulePackages`

Name-package attrset of Icingaweb 2 modules packages to enable.

If you enable modules manually (e.g. via the web ui), they will not be touched.

**Type:** `attribute set of package`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "snow" = icingaweb2Modules.theme-snow;
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.modules.doc.enable`

Whether to enable the icingaweb2 doc module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.modules.migrate.enable`

Whether to enable the icingaweb2 migrate module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.modules.monitoring.enable`

Whether to enable the icingaweb2 monitoring module.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.backends`

Monitoring backends to define

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  icinga = {
    resource = "icinga_ido";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.backends.<name>.disabled`

Disable this backend

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.backends.<name>.resource`

Name of the IDO resource

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.generalConfig.mutable`

Make config.ini of the monitoring module mutable (e.g. via the web interface).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.generalConfig.protectedVars`

List of string patterns for custom variables which should be excluded from user’s view.

**Type:** `list of string`

**Default:**

```nix
[
  "*pw*"
  "*pass*"
  "community"
]
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.mutableBackends`

Make backends.ini of the monitoring module mutable (e.g. via the web interface).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.mutableTransports`

Make commandtransports.ini of the monitoring module mutable (e.g. via the web interface).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports`

Command transports to define

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.host`

Host for the api or remote transport

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.instance`

Assign a icinga instance to this transport

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.password`

Password for the api transport

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.path`

Path to the socket for local or remote transports

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.port`

Port to connect to for the api or remote transport

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.resource`

SSH identity resource for the remote transport

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.type`

Type of this transport

**Type:** `one of "api", "local", "remote"`

**Default:**

```nix
"api"
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.monitoring.transports.<name>.username`

Username for the api or remote transport

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/module-monitoring.nix)

## `services.icingaweb2.modules.setup.enable`

Whether to enable the icingaweb2 setup module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.modules.test.enable`

Whether to enable the icingaweb2 test module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.modules.translation.enable`

Whether to enable the icingaweb2 translation module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.pool`

Name of existing PHP-FPM pool that is used to run Icingaweb2. If not specified, a pool will automatically created with default values.

**Type:** `string`

**Default:**

```nix
"icingaweb2"
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.resources`

resources.ini contents. Will automatically be converted to a .ini file.

If the value is null, no resources.ini is created and you can modify it manually (e.g. via the web interface). Note that if you set passwords here, they will go into the nix store.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  icingaweb_db = {
    db = "mysql";
    dbname = "icingaweb2";
    host = "localhost";
    password = "icingaweb2";
    type = "db";
    username = "icingaweb2";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.roles`

roles.ini contents. Will automatically be converted to a .ini file.

If the value is null, no roles.ini is created and you can modify it manually (e.g. via the web interface).

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  Administrators = {
    permissions = "*";
    users = "admin";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.timezone`

PHP-compliant timezone specification

**Type:** `string`

**Default:**

```nix
"UTC"
```

**Example:**

```nix
"Europe/Berlin"
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)

## `services.icingaweb2.virtualHost`

Name of the nginx virtualhost to use and setup. If null, no virtualhost is set up.

**Type:** `null or string`

**Default:**

```nix
"icingaweb2"
```

**Declared in:** [nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/icingaweb2/icingaweb2.nix)
