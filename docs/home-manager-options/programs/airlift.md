---
title: "programs.airlift"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/airlift.html"
license: "MIT"
options: 3
---

# programs.airlift

## `programs.airlift.enable`

Whether to enable airlift.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/airlift.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/airlift.nix)

## `programs.airlift.package`

The airlift package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.airlift
```

**Declared in:** [home-manager/modules/programs/airlift.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/airlift.nix)

## `programs.airlift.settings`

Configuration settings for airlift. All the available options can be found here: <https://artifacthub.io/packages/helm/apache-airflow/airflow?modal=values>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cluster_config_file = "/path/to/cluster/config.yaml";
  dag_path = "/path/to/dags";
  extra_volume_mounts = [
    "hostPath=/my/cool/path,containerPath=/my/mounted/path,name=a_unique_name"
  ];
  helm_chart_version = "1.0.0";
  helm_values_file = "/path/to/values.yaml";
  image = "apache/airflow:2.6.0";
  plugin_path = "/path/to/plugins";
  port = 8080;
  post_start_dag_id = "example_dag_id";
  requirements_file = "/path/to/requirements.txt";
}
```

**Declared in:** [home-manager/modules/programs/airlift.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/airlift.nix)
