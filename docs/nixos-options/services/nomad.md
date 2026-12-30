---
title: "services.nomad"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nomad"
license: "MIT"
options: 9
---

# services.nomad

## `services.nomad.enable`

Whether to enable Nomad, a distributed, highly available, datacenter-aware scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.enableDocker`

Enable Docker support. Needed for Nomad's docker driver.

Note that the docker group membership is effectively equivalent to being root, see <https://github.com/moby/moby/issues/9976>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.package`

The nomad package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nomad
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.credentials`

Credentials envs used to configure nomad secrets.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  logs_remote_write_password = "/run/keys/nomad_write_password";
}
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.dropPrivileges`

Whether the nomad agent should be run as a non-root nomad user.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.extraPackages`

Extra packages to add to `PATH` for the Nomad agent process.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ cni-plugins ]
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.extraSettingsPaths`

Additional settings paths used to configure nomad. These can be files or directories.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "/etc/nomad-mutable.json" "/run/keys/nomad-with-secrets.json" "/etc/nomad/config.d" ]
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.extraSettingsPlugins`

Additional plugins dir used to configure nomad.

**Type:** `list of (package or absolute path)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "<pluginDir>" pkgs.nomad-driver-nix pkgs.nomad-driver-podman  ]
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)

## `services.nomad.settings`

Configuration for Nomad. See the [documentation](https://www.nomadproject.io/docs/configuration) for supported values.

Notes about `data_dir`:

If `data_dir` is set to a value other than the default value of `"/var/lib/nomad"` it is the Nomad cluster manager's responsibility to make sure that this directory exists and has the appropriate permissions.

Additionally, if `dropPrivileges` is `true` then `data_dir` *cannot* be customized. Setting `dropPrivileges` to `true` enables the `DynamicUser` feature of systemd which directly manages and operates on `StateDirectory`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # A minimal config example:
  server = {
    enabled = true;
    bootstrap_expect = 1; # for demo; no fault tolerance
  };
  client = {
    enabled = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/nomad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nomad.nix)
