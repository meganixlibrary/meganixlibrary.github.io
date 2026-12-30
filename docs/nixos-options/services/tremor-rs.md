---
title: "services.tremor-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tremor-rs"
license: "MIT"
options: 6
---

# services.tremor-rs

## `services.tremor-rs.enable`

Whether to enable Tremor event- or stream-processing system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/tremor-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tremor-rs.nix)

## `services.tremor-rs.host`

The host tremor should be listening on

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/tremor-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tremor-rs.nix)

## `services.tremor-rs.loggerSettings`

Tremor logger configuration

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  refresh_rate = "30 seconds";
  appenders.stdout.kind = "console";
  root = {
    level = "warn";
    appenders = [ "stdout" ];
  };
  loggers = {
    tremor_runtime = {
      level = "debug";
      appenders = [ "stdout" ];
      additive = false;
    };
    tremor = {
      level = "debug";
      appenders = [ "stdout" ];
      additive = false;
    };
  };
}
```

**Example:**

```nix
{
  appenders = {
    stdout = {
      kind = "console";
    };
  };
  loggers = {
    tremor = {
      additive = false;
      appenders = [
        "stdout"
      ];
      level = "debug";
    };
    tremor_runtime = {
      additive = false;
      appenders = [
        "stdout"
      ];
      level = "debug";
    };
  };
  refresh_rate = "30 seconds";
  root = {
    appenders = [
      "stdout"
    ];
    level = "warn";
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/tremor-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tremor-rs.nix)

## `services.tremor-rs.port`

the port tremor should be listening on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9898
```

**Declared in:** [nixos/modules/services/monitoring/tremor-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tremor-rs.nix)

## `services.tremor-rs.tremorLibDir`

Directory where to find /lib containing tremor script files

**Type:** `absolute path`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/tremor-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tremor-rs.nix)

## `services.tremor-rs.troyFileList`

List of troy files to load.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/tremor-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tremor-rs.nix)
