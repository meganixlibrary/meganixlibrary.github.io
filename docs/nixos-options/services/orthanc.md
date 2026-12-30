---
title: "services.orthanc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.orthanc"
license: "MIT"
options: 7
---

# services.orthanc

## `services.orthanc.enable`

Whether to enable Orthanc server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)

## `services.orthanc.package`

The orthanc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.orthanc
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)

## `services.orthanc.environment`

Extra environment variables For more details see <https://orthanc.uclouvain.be/book/users/configuration.html>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    ORTHANC_NAME = "Orthanc server";
  }
''
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)

## `services.orthanc.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/orthancSecrets"
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)

## `services.orthanc.openFirewall`

Whether to open the firewall for Orthanc. This adds `services.orthanc.settings.HttpPort` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)

## `services.orthanc.settings`

Configuration written to a json file that is read by orthanc. See <https://orthanc.uclouvain.be/book/index.html> for more.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{
  HttpPort = {
    _type = "override";
    content = 8042;
    priority = 1000;
  };
  IndexDirectory = {
    _type = "override";
    content = "/var/lib/orthanc/";
    priority = 1000;
  };
  StorageDirectory = {
    _type = "override";
    content = "/var/lib/orthanc/";
    priority = 1000;
  };
}
```

**Example:**

```nix
{
  HttpPort = 12345;
  Name = "My Orthanc Server";
}
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)

## `services.orthanc.stateDir`

State directory of Orthanc.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/orthanc"
```

**Example:**

```nix
"/home/foo"
```

**Declared in:** [nixos/modules/services/misc/orthanc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/orthanc.nix)
