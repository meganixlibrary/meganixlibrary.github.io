---
title: "services.zabbixProxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zabbixProxy"
license: "MIT"
options: 17
---

# services.zabbixProxy

## `services.zabbixProxy.enable`

Whether to enable the Zabbix Proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.package`

The Zabbix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zabbix.proxy-pgsql
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.createLocally`

Whether to create a local database automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
zabbix
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/zabbix-dbpassword"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.zabbixProxy.database.type == "mysql"
then config.services.mysql.port
else config.services.postgresql.settings.port
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.socket`

Path to the unix socket file to use for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.type`

Database engine to use.

**Type:** `one of "mysql", "pgsql", "sqlite"`

**Default:**

```nix
"pgsql"
```

**Example:**

```nix
"mysql"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"zabbix"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.extraPackages`

Packages to be added to the Zabbix `PATH`. Typically used to add executables for scripts, but can be anything.

**Type:** `list of package`

**Default:**

```nix
[ net-tools nmap traceroute ]
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.listen.ip`

List of comma delimited IP addresses that the trapper should listen on. Trapper will listen on all network interfaces if this parameter is missing.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.listen.port`

Listen port for trapper.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10051
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.modules`

A set of modules to load.

**Type:** `attribute set of package`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "dummy.so" = pkgs.stdenv.mkDerivation {
    name = "zabbix-dummy-module-${cfg.package.version}";
    src = cfg.package.src;
    buildInputs = [ cfg.package ];
    sourceRoot = "zabbix-${cfg.package.version}/src/modules/dummy";
    installPhase = ''
      mkdir -p $out/lib
      cp dummy.so $out/lib/
    '';
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.openFirewall`

Open ports in the firewall for the Zabbix Proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.server`

The IP address or hostname of the Zabbix server to connect to.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)

## `services.zabbixProxy.settings`

Zabbix Proxy configuration. Refer to <https://www.zabbix.com/documentation/current/manual/appendix/config/zabbix_proxy> for details on supported values.

**Type:** `attribute set of (signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CacheSize = "1G";
  SSHKeyLocation = "/var/lib/zabbix/.ssh";
  StartPingers = 32;
}
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-proxy.nix)
