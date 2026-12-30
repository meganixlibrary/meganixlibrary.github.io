---
title: "services.oxidized"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.oxidized"
license: "MIT"
options: 9
---

# services.oxidized

## `services.oxidized.enable`

Whether to enable the oxidized configuration backup service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.package`

The oxidized package to use.

**Type:** `package`

**Default:**

```nix
pkgs.oxidized
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.configFile`

Path to the system-wide oxidized configuration file.

This file will be symlinked to `/etc/oxidized/config`.

This option is mutually exclusive with [`services.oxidized.settings`](#servicesoxidizedsettings).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.dataDir`

State directory for the oxidized service.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/oxidized"
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.group`

Group under which the oxidized service runs.

**Type:** `string`

**Default:**

```nix
"oxidized"
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.routerDB`

Path to the file/database which contains the targets for oxidized.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeText "oxidized-router.db" ''
  hostname-sw1:powerconnect:username1:password2
  hostname-sw2:procurve:username2:password2
  # ... additional hosts
''
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.settings`

[Oxidized configuration](https://github.com/ytti/oxidized/blob/master/docs/Configuration.md) as a Nix attribute set installed at `/etc/oxidized/config`.

The resulting configuration file resides in the `/nix/store`. Pass secret values via [`services.oxidized.userConfigFile`](#servicesoxidizeduserconfigfile) instead.

This option is mutually exclusive with `services.oxidied.configFile`.

> **Note:** Ruby-specific YAML tags can be passed as a quoted string. The config renderer will unquote tags starting with `!ruby/` in both keys and values.

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  debug = true;
  extensions = {
    oxidized-web = {
      listen = "127.0.0.1";
      load = true;
      port = 8888;
      vhosts = [
        "localhost"
        "127.0.0.1"
        "oxidized.example.com"
      ];
    };
  };
  input = {
    default = "ssh";
    ssh = {
      secure = true;
    };
  };
  interval = 3600;
  model_map = {
    cisco = "ios";
    dell = "powerconnect";
    hp = "procurve";
    juniper = "junos";
  };
  pid = "/var/lib/oxidized/.config/oxidized/pid";
  retries = 3;
  source = {
    csv = {
      delimiter = "!ruby/regexp /:/";
      file = "/var/lib/oxidized/.config/oxidized/router.db";
      map = {
        model = 1;
        name = 0;
        password = 3;
        username = 2;
      };
    };
    default = "csv";
  };
  use_syslog = true;
}
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.user`

User under which the oxidized service runs.

**Type:** `string`

**Default:**

```nix
"oxidized"
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)

## `services.oxidized.userConfigFile`

Path to the per-user oxidized configuration file.

This file will be symlinked to `/var/lib/oxidized/.config/oxidized/config`.

This config file is merged on top of the system-wide configuration file. which makes it suitable for passing secrets.

**Type:** `null or path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/oxidized"
```

**Declared in:** [nixos/modules/services/admin/oxidized.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/oxidized.nix)
