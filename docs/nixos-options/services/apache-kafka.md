---
title: "services.apache-kafka"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.apache-kafka"
license: "MIT"
options: 14
---

# services.apache-kafka

## `services.apache-kafka.enable`

Whether to enable Apache Kafka event streaming broker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.package`

The apacheKafka package to use.

**Type:** `package`

**Default:**

```nix
pkgs.apacheKafka
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.clusterId`

KRaft mode ClusterId used for formatting log directories. Can be generated with `kafka-storage.sh random-uuid`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.configFiles.log4jProperties`

Kafka log4j property configuration file path

**Type:** `absolute path`

**Default:**

```nix
"pkgs.writeText \"log4j.properties\" cfg.log4jProperties"
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.configFiles.serverProperties`

Kafka server.properties configuration file path. Defaults to the rendered `settings`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.formatLogDirs`

Whether to format log dirs in KRaft mode if all log dirs are unformatted, ie. they contain no meta.properties.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.formatLogDirsIgnoreFormatted`

Whether to ignore already formatted log dirs when formatting log dirs, instead of failing. Useful when replacing or adding disks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.jre`

The JRE with which to run Kafka

**Type:** `package`

**Default:**

```nix
pkgs.apacheKafka.passthru.jre
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.jvmOptions`

Extra command line options for the JVM running Kafka.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-Djava.net.preferIPv4Stack=true"
  "-Dcom.sun.management.jmxremote"
  "-Dcom.sun.management.jmxremote.local.only=true"
]
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.log4jProperties`

Kafka log4j property configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  log4j.rootLogger=INFO, stdout
  
  log4j.appender.stdout=org.apache.log4j.ConsoleAppender
  log4j.appender.stdout.layout=org.apache.log4j.PatternLayout
  log4j.appender.stdout.layout.ConversionPattern=[%d] %p %m (%c)%n
''
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.settings`

[Kafka broker configuration](https://kafka.apache.org/documentation.html#brokerconfigs) `server.properties`.

Note that .properties files contain mappings from string to string. Keys with dots are NOT represented by nested attrs in these settings, but instead as quoted strings (ie. `settings."broker.id"`, NOT `settings.broker.id`).

**Type:** `open submodule of lazy attribute set of (null or boolean or signed integer or string or list of (boolean or signed integer or string))`

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.settings."broker.id"`

Broker ID.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.settings.listeners`

Kafka Listener List. See [listeners](https://kafka.apache.org/documentation/#brokerconfigs_listeners).

**Type:** `list of string`

**Default:**

```nix
[
  "PLAINTEXT://localhost:9092"
]
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)

## `services.apache-kafka.settings."log.dirs"`

Log file directories.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/apache-kafka.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/apache-kafka.nix)
