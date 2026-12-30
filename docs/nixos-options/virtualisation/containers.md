---
title: "virtualisation.containers"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.containers"
license: "MIT"
options: 11
---

# virtualisation.containers

## `virtualisation.containers.enable`

This option enables the common /etc/containers configuration module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.containersConf.rootful.settings`

rootful containers.conf configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.containersConf.rootless.settings`

rootless containers.conf configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.containersConf.settings`

base containers.conf configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.ociSeccompBpfHook.enable`

Enable the OCI seccomp BPF hook

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.policy`

Signature verification policy file. If this option is empty the default policy file from `skopeo` will be used.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default = [ { type = "insecureAcceptAnything"; } ];
  transports = {
    docker-daemon = {
      "" = [ { type = "insecureAcceptAnything"; } ];
    };
  };
}
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.registries.settings`

registries.conf configuration.

Examine [containers-registries.conf(5)](https://github.com/containers/image/blob/main/docs/containers-registries.conf.5.md) for more information about the format.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.shortnames.enable`

Enable the usage of a collection of common aliases for fully qualified images. See https://github.com/containers/shortnames.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.storage.rootful.settings`

rootful storage.conf configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.storage.rootless.settings`

rootless storage.conf configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)

## `virtualisation.containers.storage.settings`

base storage.conf configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containers.nix)
