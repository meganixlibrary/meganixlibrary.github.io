---
title: "services.opensearch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opensearch"
license: "MIT"
options: 16
---

# services.opensearch

## `services.opensearch.enable`

Whether to enable OpenSearch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.package`

The OpenSearch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opensearch
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.dataDir`

Data directory for OpenSearch. If you change this, you need to manually create the directory. You also need to create the `opensearch` user and group, or change [`services.opensearch.user`](#servicesopensearchuser) and [`services.opensearch.group`](#servicesopensearchgroup) to existing ones with access to the directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/opensearch"
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.extraCmdLineOptions`

Extra command line options for the OpenSearch launcher.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.extraJavaOptions`

Extra command line options for Java.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-Djava.net.preferIPv4Stack=true"
]
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.group`

The group OpenSearch runs as. Should be left at default unless you have very specific needs.

**Type:** `string`

**Default:**

```nix
"opensearch"
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.logging`

opensearch logging configuration.

**Type:** `string`

**Default:**

```nix
''
  logger.action.name = org.opensearch.action
  logger.action.level = info
  
  appender.console.type = Console
  appender.console.name = console
  appender.console.layout.type = PatternLayout
  appender.console.layout.pattern = [%d{ISO8601}][%-5p][%-25c{1.}] %marker%m%n
  
  rootLogger.level = info
  rootLogger.appenderRef.console.ref = console
''
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on a server or cluster. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings`

OpenSearch configuration.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings."cluster.name"`

The name of the cluster.

**Type:** `string`

**Default:**

```nix
"opensearch"
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings."discovery.type"`

The type of discovery to use.

**Type:** `string`

**Default:**

```nix
"single-node"
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings."http.port"`

The port to listen on for HTTP traffic.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9200
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings."network.host"`

Which address this service should listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings."plugins.security.disabled"`

Whether to enable the security plugin, `plugins.security.ssl.transport.keystore_filepath` or `plugins.security.ssl.transport.server.pemcert_filepath` and `plugins.security.ssl.transport.client.pemcert_filepath` must be set for this plugin to be enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.settings."transport.port"`

The port to listen on for transport traffic.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9300
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)

## `services.opensearch.user`

The user OpenSearch runs as. Should be left at default unless you have very specific needs.

**Type:** `string`

**Default:**

```nix
"opensearch"
```

**Declared in:** [nixos/modules/services/search/opensearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch.nix)
