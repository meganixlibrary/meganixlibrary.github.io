---
title: "services.hbase-standalone"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hbase-standalone"
license: "MIT"
options: 7
---

# services.hbase-standalone

## `services.hbase-standalone.enable`

Whether to enable HBase master in standalone mode with embedded regionserver and zookeper. Do not use this configuration for production nor for evaluating HBase performance .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)

## `services.hbase-standalone.package`

The hbase package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hbase
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)

## `services.hbase-standalone.dataDir`

Specifies location of HBase database files. This location should be writable and readable for the user the HBase service runs as (hbase by default).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hbase"
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)

## `services.hbase-standalone.group`

Group account under which HBase runs.

**Type:** `string`

**Default:**

```nix
"hbase"
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)

## `services.hbase-standalone.logDir`

Specifies the location of HBase log files.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/hbase"
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)

## `services.hbase-standalone.settings`

configurations in hbase-site.xml, see <https://github.com/apache/hbase/blob/master/hbase-server/src/test/resources/hbase-site.xml> for details.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  "hbase.rootdir" = "file://${config.services.hbase-standalone.dataDir}/hbase";
  "hbase.zookeeper.property.dataDir" = "${config.services.hbase-standalone.dataDir}/zookeeper";
}
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)

## `services.hbase-standalone.user`

User account under which HBase runs.

**Type:** `string`

**Default:**

```nix
"hbase"
```

**Declared in:** [nixos/modules/services/databases/hbase-standalone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/hbase-standalone.nix)
