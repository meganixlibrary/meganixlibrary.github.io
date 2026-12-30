---
title: "services.qdrant"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.qdrant"
license: "MIT"
options: 4
---

# services.qdrant

## `services.qdrant.enable`

Whether to enable Vector Search Engine for the next generation of AI applications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/qdrant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/qdrant.nix)

## `services.qdrant.package`

The qdrant package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qdrant
```

**Declared in:** [nixos/modules/services/search/qdrant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/qdrant.nix)

## `services.qdrant.settings`

Configuration for Qdrant Refer to <https://github.com/qdrant/qdrant/blob/master/config/config.yaml> for details on supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  storage = {
    storage_path = "/var/lib/qdrant/storage";
    snapshots_path = "/var/lib/qdrant/snapshots";
  };
  hsnw_index = {
    on_disk = true;
  };
  service = {
    host = "127.0.0.1";
    http_port = 6333;
    grpc_port = 6334;
  };
  telemetry_disabled = true;
}
```

**Example:**

```nix
{
  hsnw_index = {
    on_disk = true;
  };
  service = {
    grpc_port = 6334;
    host = "127.0.0.1";
    http_port = 6333;
  };
  storage = {
    snapshots_path = "/var/lib/qdrant/snapshots";
    storage_path = "/var/lib/qdrant/storage";
  };
  telemetry_disabled = true;
}
```

**Declared in:** [nixos/modules/services/search/qdrant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/qdrant.nix)

## `services.qdrant.webUIPackage`

The qdrant-web-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qdrant-web-ui
```

**Declared in:** [nixos/modules/services/search/qdrant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/qdrant.nix)
