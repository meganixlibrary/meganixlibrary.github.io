---
title: "virtualisation.docker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.docker"
license: "MIT"
options: 24
---

# virtualisation.docker

## `virtualisation.docker.enable`

This option enables docker, a daemon that manages linux containers. Users in the "docker" group can interact with the daemon (e.g. to start or stop containers) using the `docker` command line tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.enableNvidia`

**Deprecated**, please use [`hardware.nvidia-container-toolkit.enable`](../hardware/nvidia-container-toolkit.md#hardwarenvidia-container-toolkitenable) instead.

Enable Nvidia GPU support inside docker containers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.enableOnBoot`

When enabled dockerd is started on boot. This is required for containers which are created with the `--restart=always` flag to work. If this option is disabled, docker might be started on demand by socket activation.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.package`

The docker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.docker
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.enable`

Whether to periodically prune Docker resources. If enabled, a systemd timer will run `docker system prune -f` as specified by the `dates` option.

NOTE: by default this does not prune volumes. Anonymous volumes can be pruned by passing "--volumes" to [autoPrune.flags](#virtualisationdockerautopruneflags).

To prune all volumes (not just anonymous ones) [`autoPrune.allVolumes.enable`](#virtualisationdockerautopruneallvolumesenable) must be used.

See [upstream documentation](https://docs.docker.com/reference/cli/docker/system/prune/#description) for further information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.allVolumes.enable`

Whether to periodically prune all Docker volumes when auto pruning other docker resources by running `docker volume prune --force --all`

To prune only anonymous volumes, instead pass `--volumes` to `autoPrune.flags`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.allVolumes.flags`

Any additional flags passed to `docker volume prune --force --all`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--filter=label=<label>"
]
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.dates`

Specification (in the format described by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)) of the time at which the prune will occur.

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.flags`

Any additional flags passed to `docker system prune`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--all"
]
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.persistent`

Takes a boolean argument. If true, the time when the service unit was last triggered is stored on disk. When the timer is activated, the service unit is triggered immediately if it would have been triggered at least once during the time when the timer was inactive. Such triggering is nonetheless subject to the delay imposed by RandomizedDelaySec=. This is useful to catch up on missed runs of the service when the system was powered down.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.autoPrune.randomizedDelaySec`

Add a randomized delay before each auto prune. The delay will be chosen between zero and this value. This value must be a time span in the format specified by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"0"
```

**Example:**

```nix
"45min"
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.daemon.settings`

Configuration for docker daemon. The attributes are serialized to JSON used as daemon.conf. See <https://docs.docker.com/engine/reference/commandline/dockerd/#daemon-configuration-file>

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  fixed-cidr-v6 = "fd00::/80";
  ipv6 = true;
  live-restore = true;
}
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.daemon.settings.live-restore`

Allow dockerd to be restarted without affecting running container. This option is incompatible with docker swarm.

**Type:** `boolean`

**Default:**

```nix
lib.versionOlder config.system.stateVersion "24.11"
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.extraOptions`

The extra command-line options to pass to `docker` daemon.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.extraPackages`

Extra packages to add to PATH for the docker daemon process.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ criu ]
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.listenOptions`

A list of unix and tcp docker should listen to. The format follows ListenStream as described in [`systemd.socket(5)`](https://www.freedesktop.org/software/systemd/man/systemd.socket.html).

**Type:** `list of string`

**Default:**

```nix
[
  "/run/docker.sock"
]
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.liveRestore`

Alias of [`virtualisation.docker.daemon.settings.live-restore`](#virtualisationdockerdaemonsettingslive-restore).

**Type:** `submodule`

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.logDriver`

This option determines which Docker log driver to use.

**Type:** `one of "none", "json-file", "syslog", "journald", "gelf", "fluentd", "awslogs", "splunk", "etwlogs", "gcplogs", "local"`

**Default:**

```nix
"journald"
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)

## `virtualisation.docker.rootless.enable`

This option enables docker in a rootless mode, a daemon that manages linux containers. To interact with the daemon, one needs to set `DOCKER_HOST=unix://$XDG_RUNTIME_DIR/docker.sock`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker-rootless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker-rootless.nix)

## `virtualisation.docker.rootless.package`

The docker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.docker
```

**Declared in:** [nixos/modules/virtualisation/docker-rootless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker-rootless.nix)

## `virtualisation.docker.rootless.daemon.settings`

Configuration for docker daemon. The attributes are serialized to JSON used as daemon.conf. See <https://docs.docker.com/engine/reference/commandline/dockerd/#daemon-configuration-file>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  fixed-cidr-v6 = "fd00::/80";
  ipv6 = true;
}
```

**Declared in:** [nixos/modules/virtualisation/docker-rootless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker-rootless.nix)

## `virtualisation.docker.rootless.extraPackages`

Extra packages to add to PATH for the docker daemon process.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/docker-rootless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker-rootless.nix)

## `virtualisation.docker.rootless.setSocketVariable`

Point `DOCKER_HOST` to rootless Docker instance for normal users by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/docker-rootless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker-rootless.nix)

## `virtualisation.docker.storageDriver`

This option determines which Docker [storage driver](https://docs.docker.com/storage/storagedriver/select-storage-driver/) to use. By default it lets docker automatically choose the preferred storage driver. However, it is recommended to specify a storage driver explicitly, as docker's default varies over versions.

> **Warning:** Changing the storage driver will cause any existing containers and images to become inaccessible.

**Type:** `null or one of "aufs", "btrfs", "devicemapper", "overlay", "overlay2", "zfs"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/docker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/docker.nix)
