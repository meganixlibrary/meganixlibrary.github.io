---
title: "services.logstash"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.logstash"
license: "MIT"
options: 13
---

# services.logstash

## `services.logstash.enable`

Enable logstash.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.package`

The logstash package to use.

**Type:** `package`

**Default:**

```nix
pkgs.logstash
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.dataDir`

A path to directory writable by logstash that it uses to store data. Plugins will also have access to this path.

**Type:** `string`

**Default:**

```nix
"/var/lib/logstash"
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.extraJvmOptions`

Extra JVM options, one per line (jvm.options format).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  -Xms2g
  -Xmx2g
''
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.extraSettings`

Extra Logstash settings in YAML format.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  pipeline:
    batch:
      size: 125
      delay: 5
''
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.filterConfig`

logstash filter configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  if [type] == "syslog" {
    # Keep only relevant systemd fields
    # https://www.freedesktop.org/software/systemd/man/systemd.journal-fields.html
    prune {
      whitelist_names => [
        "type", "@timestamp", "@version",
        "MESSAGE", "PRIORITY", "SYSLOG_FACILITY"
      ]
    }
  }
''
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.filterWorkers`

The quantity of filter workers to run.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.inputConfig`

Logstash input configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"generator { }"
```

**Example:**

```nix
''
  # Read from journal
  pipe {
    command => "${config.systemd.package}/bin/journalctl -f -o json"
    type => "syslog" codec => json {}
  }
''
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.listenAddress`

Address on which to start webserver.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.logLevel`

Logging verbosity level.

**Type:** `one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
"warn"
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.outputConfig`

Logstash output configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"stdout { codec => rubydebug }"
```

**Example:**

```nix
''
  redis { host => ["localhost"] data_type => "list" key => "logstash" codec => json }
  elasticsearch { }
''
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.plugins`

The paths to find other logstash plugins in.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.logstash-contrib ]
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)

## `services.logstash.port`

Port on which to start webserver.

**Type:** `string`

**Default:**

```nix
"9292"
```

**Declared in:** [nixos/modules/services/logging/logstash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logstash.nix)
