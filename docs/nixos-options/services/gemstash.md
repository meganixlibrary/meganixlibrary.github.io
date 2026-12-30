---
title: "services.gemstash"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gemstash"
license: "MIT"
options: 8
---

# services.gemstash

## `services.gemstash.enable`

Whether to enable gemstash, a cache for rubygems.org and a private gem server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.package`

The gemstash package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gemstash
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.openFirewall`

Whether to open the firewall for the port in `services.gemstash.bind`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.settings`

Configuration for Gemstash. The details can be found at in [gemstash documentation](https://github.com/rubygems/gemstash/blob/master/man/gemstash-configuration.5.md). Each key set here is automatically prefixed with ":" to match the gemstash expectations.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.settings.base_path`

Path to store the gem files and the sqlite database. If left unchanged, the directory will be created.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/gemstash"
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.settings.bind`

Host and port combination for the server to listen on.

**Type:** `string`

**Default:**

```nix
"tcp://0.0.0.0:9292"
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.settings.db_adapter`

Which database type to use. For choices other than sqlite3, the dbUrl has to be specified as well.

**Type:** `null or one of "sqlite3", "postgres", "mysql", "mysql2"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)

## `services.gemstash.settings.db_url`

The database to connect to when using postgres, mysql, or mysql2.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/development/gemstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/gemstash.nix)
