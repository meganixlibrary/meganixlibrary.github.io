---
title: "services.filebeat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.filebeat"
license: "MIT"
options: 8
---

# services.filebeat

## `services.filebeat.enable`

Whether to enable filebeat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.package`

The filebeat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.filebeat
```

**Example:**

```nix
filebeat7
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.inputs`

Inputs specify how Filebeat locates and processes input data.

This is like `services.filebeat.settings.filebeat.inputs`, but structured as an attribute set. This has the benefit that multiple NixOS modules can contribute settings to a single filebeat input.

An input type can be specified multiple times by choosing a different `<name>` for each, but setting [`services.filebeat.inputs.<name>.type`](#servicesfilebeatinputsnametype) to the same value.

See <https://www.elastic.co/guide/en/beats/filebeat/current/configuration-filebeat-options.html>.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  journald.id = "everything";  # Only for filebeat7
  log = {
    enabled = true;
    paths = [
      "/var/log/*.log"
    ];
  };
};
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.inputs.<name>.type`

The input type.

Look for the value after `type:` on the individual input pages linked from <https://www.elastic.co/guide/en/beats/filebeat/current/configuration-filebeat-options.html>.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.modules`

Filebeat modules provide a quick way to get started processing common log formats. They contain default configurations, Elasticsearch ingest pipeline definitions, and Kibana dashboards to help you implement and deploy a log monitoring solution.

This is like `services.filebeat.settings.filebeat.modules`, but structured as an attribute set. This has the benefit that multiple NixOS modules can contribute settings to a single filebeat module.

A module can be specified multiple times by choosing a different `<name>` for each, but setting [`services.filebeat.modules.<name>.module`](#servicesfilebeatmodulesnamemodule) to the same value.

See <https://www.elastic.co/guide/en/beats/filebeat/current/filebeat-modules.html>.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nginx = {
    access = {
      enabled = true;
      var.paths = [ "/path/to/log/nginx/access.log*" ];
    };
    error = {
      enabled = true;
      var.paths = [ "/path/to/log/nginx/error.log*" ];
    };
  };
};
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.modules.<name>.module`

The name of the module.

Look for the value after `module:` on the individual input pages linked from <https://www.elastic.co/guide/en/beats/filebeat/current/filebeat-modules.html>.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.settings`

Configuration for filebeat. See <https://www.elastic.co/guide/en/beats/filebeat/current/filebeat-reference-yml.html> for supported values.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting `filebeat.yml` file, the `output.elasticsearch.password` key will be set to the contents of the `/var/keys/elasticsearch_password` file.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  settings = {
    output.elasticsearch = {
      hosts = [ "myEShost:9200" ];
      username = "filebeat_internal";
      password = { _secret = "/var/keys/elasticsearch_password"; };
    };
    logging.level = "info";
  };
};
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)

## `services.filebeat.settings.output.elasticsearch.hosts`

The list of Elasticsearch nodes to connect to.

The events are distributed to these nodes in round robin order. If one node becomes unreachable, the event is automatically sent to another node. Each Elasticsearch node can be defined as a URL or IP:PORT. For example: `http://192.15.3.2`, `https://es.found.io:9230` or `192.24.3.2:9300`. If no port is specified, `9200` is used.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1:9200"
]
```

**Example:**

```nix
[
  "myEShost:9200"
]
```

**Declared in:** [nixos/modules/services/logging/filebeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/filebeat.nix)
