---
title: "services.druid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.druid"
license: "MIT"
options: 46
---

# services.druid

## `services.druid.package`

The apache-druid package to use.

**Type:** `package`

**Default:**

```nix
pkgs.druid
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.broker.enable`

Whether to enable Druid Broker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.broker.config`

(key=value) Configuration to be written to runtime.properties of the druid Druid Broker <https://druid.apache.org/docs/latest/configuration/index.html>

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.plainTextPort" = "8082";
  "druid.service" = "servicename";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.broker.jdk`

The JDK package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk17_headless
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.broker.jvmArgs`

Arguments to pass to the JVM

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.broker.openFirewall`

Open firewall ports for Druid Broker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.broker.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.commonConfig`

(key=value) Configuration to be written to common.runtime.properties

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.extensions.loadList" = "[ \"mysql-metadata-storage\" ]";
  "druid.metadata.storage.connector.connectURI" = "jdbc:mysql://localhost:3306/druid";
  "druid.metadata.storage.type" = "mysql";
  "druid.zk.service.host" = "localhost:2181";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.commonTmpDirs`

Common List of directories used by druid processes

**Type:** `list of string`

**Default:**

```nix
[
  "/var/log/druid/requests"
]
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.coordinator.enable`

Whether to enable Druid Coordinator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.coordinator.config`

(key=value) Configuration to be written to runtime.properties of the druid Druid Coordinator <https://druid.apache.org/docs/latest/configuration/index.html>

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.plainTextPort" = "8082";
  "druid.service" = "servicename";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.coordinator.jdk`

The JDK package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk17_headless
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.coordinator.jvmArgs`

Arguments to pass to the JVM

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.coordinator.openFirewall`

Open firewall ports for Druid Coordinator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.coordinator.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.extraClassPaths`

Extra classpath to include in the jvm

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.extraConfDirs`

Extra Conf Dirs to include in the jvm

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.enable`

Whether to enable Druid Historical.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.config`

(key=value) Configuration to be written to runtime.properties of the druid Druid Historical <https://druid.apache.org/docs/latest/configuration/index.html>

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.plainTextPort" = "8082";
  "druid.service" = "servicename";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.jdk`

The JDK package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk17_headless
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.jvmArgs`

Arguments to pass to the JVM

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.openFirewall`

Open firewall ports for Druid Historical.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.segmentLocations`

Locations where the historical will store its data.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.segmentLocations.*.freeSpacePercent`

Druid Historical will fail to write if it exceeds this value

**Type:** `floating point number`

**Default:**

```nix
1.0
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.segmentLocations.*.maxSize`

Max size the druid historical can occupy

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.historical.segmentLocations.*.path`

the path to store the segments

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.log4j`

Log4j Configuration for the druid process

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.middleManager.enable`

Whether to enable Druid middleManager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.middleManager.config`

(key=value) Configuration to be written to runtime.properties of the druid Druid middleManager <https://druid.apache.org/docs/latest/configuration/index.html>

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.plainTextPort" = "8082";
  "druid.service" = "servicename";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.middleManager.jdk`

The JDK package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk17_headless
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.middleManager.jvmArgs`

Arguments to pass to the JVM

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.middleManager.openFirewall`

Open firewall ports for Druid middleManager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.middleManager.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.overlord.enable`

Whether to enable Druid Overlord.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.overlord.config`

(key=value) Configuration to be written to runtime.properties of the druid Druid Overlord <https://druid.apache.org/docs/latest/configuration/index.html>

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.plainTextPort" = "8082";
  "druid.service" = "servicename";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.overlord.jdk`

The JDK package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk17_headless
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.overlord.jvmArgs`

Arguments to pass to the JVM

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.overlord.openFirewall`

Open firewall ports for Druid Overlord.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.overlord.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.router.enable`

Whether to enable Druid Router.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.router.config`

(key=value) Configuration to be written to runtime.properties of the druid Druid Router <https://druid.apache.org/docs/latest/configuration/index.html>

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "druid.plainTextPort" = "8082";
  "druid.service" = "servicename";
}
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.router.jdk`

The JDK package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk17_headless
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.router.jvmArgs`

Arguments to pass to the JVM

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.router.openFirewall`

Open firewall ports for Druid Router.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)

## `services.druid.router.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/druid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/druid/default.nix)
