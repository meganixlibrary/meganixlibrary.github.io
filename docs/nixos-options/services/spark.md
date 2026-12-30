---
title: "services.spark"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.spark"
license: "MIT"
options: 12
---

# services.spark

## `services.spark.package`

The spark package to use.

**Type:** `package`

**Default:**

```nix
pkgs.spark
```

**Example:**

```nix
spark.overrideAttrs (super: rec {
  pname = "spark";
  version = "2.4.4";

  src = pkgs.fetchzip {
    url    = "mirror://apache/spark/"${pname}-${version}/${pname}-${version}-bin-without-hadoop.tgz";
    sha256 = "1a9w5k0207fysgpxx6db3a00fs5hdc2ncx99x4ccy2s0v5ndc66g";
  };
})
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.confDir`

Spark configuration directory. Spark will use the configuration files (spark-defaults.conf, spark-env.sh, log4j.properties, etc) from this directory.

**Type:** `absolute path`

**Default:**

```nix
"${package}/conf"
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.logDir`

Spark log directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/spark"
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.master.enable`

Whether to enable Spark master service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.master.bind`

Address the spark master binds to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.master.extraEnvironment`

Extra environment variables to pass to spark master. See spark-standalone documentation.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SPARK_MASTER_OPTS = "-Dspark.deploy.defaultCores=5";
  SPARK_MASTER_WEBUI_PORT = 8181;
}
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.master.restartIfChanged`

Automatically restart master service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.worker.enable`

Whether to enable Spark worker service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.worker.extraEnvironment`

Extra environment variables to pass to spark worker.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SPARK_WORKER_CORES = 5;
  SPARK_WORKER_MEMORY = "2g";
}
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.worker.master`

Address of the spark master.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:7077"
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.worker.restartIfChanged`

Automatically restart worker service on config change. This can be set to false to defer restarts on clusters running critical applications. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)

## `services.spark.worker.workDir`

Spark worker work dir.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/spark"
```

**Declared in:** [nixos/modules/services/cluster/spark/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/spark/default.nix)
