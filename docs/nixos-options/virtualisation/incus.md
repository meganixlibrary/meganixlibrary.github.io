---
title: "virtualisation.incus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.incus"
license: "MIT"
options: 13
---

# virtualisation.incus

## `virtualisation.incus.enable`

Whether to enable incusd, a daemon that manages containers and virtual machines.

Users in the "incus-admin" group can interact with the daemon (e.g. to start or stop containers) using the `incus` command line tool, among others. Users in the "incus" group can also interact with the daemon, but with lower permissions (i.e. administrative operations are forbidden). .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.package`

The incus-lts package to use.

**Type:** `package`

**Default:**

```nix
pkgs.incus-lts
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.agent.enable`

Whether to enable Incus agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/incus-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus-agent.nix)

## `virtualisation.incus.clientPackage`

The incus client package to use. This package is added to PATH.

**Type:** `package`

**Default:**

```nix
config.virtualisation.incus.package.client
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.lxcPackage`

The lxc package to use.

**Type:** `package`

**Default:**

```nix
config.virtualisation.lxc.package
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.preseed`

Configuration for Incus preseed, see <https://linuxcontainers.org/incus/docs/main/howto/initialize/#non-interactive-configuration> for supported values.

Changes to this will be re-applied to Incus which will overwrite existing entities or create missing ones, but entities will *not* be removed by preseed.

**Type:** `null or (open submodule of (YAML 1.1 value))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  networks = [
    {
      config = {
        "ipv4.address" = "10.0.100.1/24";
        "ipv4.nat" = "true";
      };
      name = "incusbr0";
      type = "bridge";
    }
  ];
  profiles = [
    {
      devices = {
        eth0 = {
          name = "eth0";
          network = "incusbr0";
          type = "nic";
        };
        root = {
          path = "/";
          pool = "default";
          size = "35GiB";
          type = "disk";
        };
      };
      name = "default";
    }
  ];
  storage_pools = [
    {
      config = {
        source = "/var/lib/incus/storage-pools/default";
      };
      driver = "dir";
      name = "default";
    }
  ];
}
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.socketActivation`

Whether to enable socket-activation for starting incus.service. Enabling this option will stop incus.service from starting automatically on boot. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.softDaemonRestart`

Allow for incus.service to be stopped without affecting running instances.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.startTimeout`

Time to wait (in seconds) for incusd to become ready to process requests. If incusd does not reply within the configured time, `incus.service` will be considered failed and systemd will attempt to restart it.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.storage.truenas.enable`

Whether to enable TrueNAS storage driver support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.ui.enable`

Whether to enable Incus Web UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.ui.package`

The incus-ui-canonical package to use.

**Type:** `package`

**Default:**

```nix
pkgs.incus-ui-canonical
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)

## `virtualisation.incus.useACMEHost`

Host of an existing Let's Encrypt certificate to use for TLS. *Note that this option does not create any certificates and it doesn't add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"incus.example.com"
```

**Declared in:** [nixos/modules/virtualisation/incus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/incus.nix)
