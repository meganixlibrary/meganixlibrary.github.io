---
title: "services.clickhouse"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.clickhouse"
license: "MIT"
options: 6
---

# services.clickhouse

## `services.clickhouse.enable`

Whether to enable ClickHouse database server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/clickhouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/clickhouse.nix)

## `services.clickhouse.package`

The clickhouse package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clickhouse
```

**Example:**

```nix
pkgs.clickhouse-lts
```

**Declared in:** [nixos/modules/services/databases/clickhouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/clickhouse.nix)

## `services.clickhouse.extraServerConfig`

Additional raw XML configuration for ClickHouse server.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  <clickhouse>
    <max_connections>500</max_connections>
    <keep_alive_timeout>3</keep_alive_timeout>
  </clickhouse>
''
```

**Declared in:** [nixos/modules/services/databases/clickhouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/clickhouse.nix)

## `services.clickhouse.extraUsersConfig`

Additional raw XML configuration for ClickHouse server.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  <clickhouse>
    <users>
      <readonly>
        <profile>readonly</profile>
      </readonly>
    </users>
  </clickhouse>
''
```

**Declared in:** [nixos/modules/services/databases/clickhouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/clickhouse.nix)

## `services.clickhouse.serverConfig`

Your `config.yaml` as a Nix attribute set. Check the [documentation](https://clickhouse.com/docs/operations/configuration-files) for possible options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  http_port = 8123;
  tcp_port = 9000;

  remote_servers = {
    default = {
      shard = {
        replica = [
          { host = "::"; port = "9000"; }
          { host = "::"; port = "9001"; }
          { host = "::"; port = "9002"; }
        ];
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/databases/clickhouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/clickhouse.nix)

## `services.clickhouse.usersConfig`

Your `users.yaml` as a Nix attribute set. Check the [documentation](https://clickhouse.com/docs/operations/configuration-files#user-settings) for possible options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  profiles = {};

  users = {
    default = {
      profile = "default";
      password_sha256_hex = "36dd292533174299fb0c34665df468bb881756ca9eaf9757d0cfde38f9ededa1";  # `echo -n verysecret | sha256sum`
    };
  };
}
```

**Declared in:** [nixos/modules/services/databases/clickhouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/clickhouse.nix)
