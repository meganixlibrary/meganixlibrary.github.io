---
title: "services.traccar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.traccar"
license: "MIT"
options: 6
---

# services.traccar

## `services.traccar.enable`

Whether to enable Traccar, an open source GPS tracking system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/traccar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/traccar.nix)

## `services.traccar.package`

The traccar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.traccar
```

**Declared in:** [nixos/modules/services/monitoring/traccar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/traccar.nix)

## `services.traccar.environment`

Extra environment variables to pass to Traccar. Secrets should be passed using the [`services.traccar.environmentFile`](#servicestraccarenvironmentfile) option instead.

See [the documentation](https://www.traccar.org/configuration-file/) for more information.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CONFIG_USE_ENVIRONMENT_VARIABLES = "true";
  DATABASE_URL = "jdbc:postgresql://localhost/traccar?socketFactory=org.newsclub.net.unix.AFUNIXSocketFactory$FactoryArg&socketFactoryArg=/run/postgresql/.s.PGSQL.5432";
}
```

**Declared in:** [nixos/modules/services/monitoring/traccar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/traccar.nix)

## `services.traccar.environmentFile`

File containing environment variables to substitute in the configuration before starting Traccar.

Can be used for storing the secrets without making them available in the world-readable Nix store.

For example, you can set `services.traccar.settings.database.password = "$TRACCAR_DB_PASSWORD"` and then specify `TRACCAR_DB_PASSWORD="<secret>"` in the environment file. This value will get substituted in the configuration file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/traccar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/traccar.nix)

## `services.traccar.settings`

`config.xml` configuration as a Nix attribute set. This option is ignored if `settingsFile` is set.

Nested attributes get translated to a properties entry in the traccar configuration. For instance: `mail.smtp.port = "25"` results in the following entry: `<entry key='mail.smtp.port'>25</entry>`

Secrets should be specified using `environmentFile` instead of this world-readable attribute set. [Traccar - Configuration File](https://www.traccar.org/configuration-file/).

**Type:** `unspecified value`

**Default:**

```nix
{
  database = {
    driver = "org.h2.Driver";
    password = "";
    url = "jdbc:h2:/var/lib/traccar/traccar";
    user = "sa";
  };
  logger = {
    console = "true";
  };
  web = {
    override = "/var/lib/traccar/override";
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/traccar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/traccar.nix)

## `services.traccar.settingsFile`

File used as configuration for traccar. When specified, `settings` is ignored.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/traccar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/traccar.nix)
