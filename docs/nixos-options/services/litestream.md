---
title: "services.litestream"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.litestream"
license: "MIT"
options: 4
---

# services.litestream

## `services.litestream.enable`

Whether to enable litestream.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/litestream/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/litestream/default.nix)

## `services.litestream.package`

The litestream package to use.

**Type:** `package`

**Default:**

```nix
pkgs.litestream
```

**Declared in:** [nixos/modules/services/network-filesystems/litestream/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/litestream/default.nix)

## `services.litestream.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service without adding them to the world-readable Nix store, by specifying placeholder variables as the option value in Nix and setting these variables accordingly in the environment file.

By default, Litestream will perform environment variable expansion within the config file before reading it. Any references to \$VAR or \${VAR} formatted variables will be replaced with their environment variable values. If no value is set then it will be replaced with an empty string.

```
  # Content of the environment file
  LITESTREAM_ACCESS_KEY_ID=AKIAxxxxxxxxxxxxxxxx
  LITESTREAM_SECRET_ACCESS_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxx
```

Note that this file needs to be available on the host on which this exporter is running.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/litestream"
```

**Declared in:** [nixos/modules/services/network-filesystems/litestream/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/litestream/default.nix)

## `services.litestream.settings`

See the [documentation](https://litestream.io/reference/config/).

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  dbs = [
    {
      path = "/var/lib/db1";
      replicas = [
        {
          url = "s3://mybkt.litestream.io/db1";
        }
      ];
    }
  ];
}
```

**Declared in:** [nixos/modules/services/network-filesystems/litestream/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/litestream/default.nix)
