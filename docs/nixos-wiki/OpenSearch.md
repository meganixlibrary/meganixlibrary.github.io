---
title: "OpenSearch"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/OpenSearch"
license: "MIT"
updated: "2026-11-14"
revision: 35429
---

# OpenSearch

## Install

```
  services.opensearch.enable = true;
```

## Configuration

By default OpenSearch is configured to run as a single-node. You can modify any OpenSearch configuration using services.opensearch.settings. Example:

```nix
  services.opensearch.enable = true;
  services.opensearch.settings = {
    "cluster.name" = "my-cluster";
  };
```
