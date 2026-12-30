---
title: "services.meshcentral"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.meshcentral"
license: "MIT"
options: 3
---

# services.meshcentral

## `services.meshcentral.enable`

Whether to enable MeshCentral computer management server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/meshcentral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/meshcentral.nix)

## `services.meshcentral.package`

The meshcentral package to use.

**Type:** `package`

**Default:**

```nix
pkgs.meshcentral
```

**Declared in:** [nixos/modules/services/admin/meshcentral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/meshcentral.nix)

## `services.meshcentral.settings`

Settings for MeshCentral. Refer to upstream documentation for details:

- [JSON Schema definition](https://github.com/Ylianst/MeshCentral/blob/master/meshcentral-config-schema.json)
- [simple sample configuration](https://github.com/Ylianst/MeshCentral/blob/master/sample-config.json)
- [complex sample configuration](https://github.com/Ylianst/MeshCentral/blob/master/sample-config-advanced.json)
- [Old homepage with documentation link](https://www.meshcommander.com/meshcentral2)

**Type:** `open submodule of attribute set of (JSON value)`

**Example:**

```nix
{
  domains = {
    "" = {
      certUrl = "https://meshcentral.example.com/";
    };
  };
  settings = {
    Cert = "meshcentral.example.com";
    Port = 4430;
    TlsOffload = "10.0.0.2,fd42::2";
    WANonly = true;
  };
}
```

**Declared in:** [nixos/modules/services/admin/meshcentral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/meshcentral.nix)
