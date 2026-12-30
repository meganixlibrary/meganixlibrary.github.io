---
title: "services.beszel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.beszel"
license: "MIT"
options: 21
---

# services.beszel

## `services.beszel.agent.enable`

Whether to enable beszel agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.package`

The beszel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.beszel
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.dataDir`

Data directory of beszel-agent.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/beszel-agent"
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.environment`

Environment variables for configuring the beszel-agent service. This field will end up public in /nix/store, for secret values (such as `KEY`) use `environmentFile`.

See <https://www.beszel.dev/guide/environment-variables#agent> for available options.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.environment.GPU_COLLECTOR`

GPU collectors to use, in priority order. Overrides the agent's auto-detection; the packages needed by the selected collectors are added to the service path. If empty, the agent auto-detects available collectors. `rocm-smi` is deprecated upstream in favour of `amd_sysfs`, and `intel_gpu_top` is not used on the xe driver, where `intel_sysfs` is preferred.

Access to GPU device nodes is only granted for the collectors listed here, so a collector provided through [`services.beszel.agent.extraPath`](#servicesbeszelagentextrapath) has to be listed as well.

**Type:** `(list of (one of "amd_sysfs", "intel_gpu_top", "intel_sysfs", "nvidia-smi", "nvml", "nvtop", "rocm-smi")) or string convertible to it`

**Default:**

derived from [`services.xserver.videoDrivers`](xserver.md#servicesxservervideodrivers)

**Example:**

```nix
[
  "nvidia-smi"
  "intel_gpu_top"
]
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.environment.SKIP_GPU`

Whether to disable GPU monitoring. Enabling this option will skip GPU tracking.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.environment.SKIP_SYSTEMD`

Whether to disable systemd service monitoring. Enabling this option will skip systemd tracking and its setup in NixOS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.environment.SKIP_SYSTEMD_LOGS`

Whether to disable systemd service logs. Enabling this option stops the agent from reading the system journal and drops its membership in the `systemd-journal` group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.environmentFile`

File path containing environment variables for configuring the beszel-agent service in the format of an EnvironmentFile. See [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.extraPath`

Extra packages to add to beszel path (such as nvidia-smi or rocm-smi).

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.openFirewall`

Whether to open the firewall port (default 45876).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.smartmon.enable`

Include services.beszel.agent.smartmon.package in the Beszel agent path for disk monitoring and add the agent to the disk group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.smartmon.package`

The smartmontools package to use.

**Type:** `package`

**Default:**

```nix
pkgs.smartmontools
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.agent.smartmon.deviceAllow`

List of device paths to allow access to for SMART monitoring. This is only needed if the ambient capabilities are not sufficient. Devices will be granted read-only access.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/sda"
  "/dev/sdb"
  "/dev/nvme0"
]
```

**Declared in:** [nixos/modules/services/monitoring/beszel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-agent.nix)

## `services.beszel.hub.enable`

Whether to enable beszel hub.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)

## `services.beszel.hub.package`

The beszel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.beszel
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)

## `services.beszel.hub.dataDir`

Data directory of beszel-hub.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/beszel-hub"
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)

## `services.beszel.hub.environment`

Environment variables passed to the systemd service. See <https://www.beszel.dev/guide/environment-variables#hub> for available options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DISABLE_PASSWORD_AUTH = "true";
}
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)

## `services.beszel.hub.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store. See [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)

## `services.beszel.hub.host`

Host or address this beszel hub listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)

## `services.beszel.hub.port`

Port for this beszel hub to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8090
```

**Example:**

```nix
3002
```

**Declared in:** [nixos/modules/services/monitoring/beszel-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/beszel-hub.nix)
