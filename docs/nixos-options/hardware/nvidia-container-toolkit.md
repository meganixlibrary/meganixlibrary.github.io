---
title: "hardware.nvidia-container-toolkit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.nvidia-container-toolkit"
license: "MIT"
options: 15
---

# hardware.nvidia-container-toolkit

## `hardware.nvidia-container-toolkit.enable`

Enable dynamic CDI configuration for Nvidia devices by running nvidia-container-toolkit on boot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.enable-hooks`

List of hooks to enable when generating the CDI specification. Each hook name will be passed as `--enable-hook <hook-name>` to nvidia-ctk. Set to an empty list to enable no hooks.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.package`

The nvidia-container-toolkit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nvidia-container-toolkit
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.csv-files`

The path to the list of CSV files to use when generating the CDI specification in CSV mode.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.device-name-strategy`

Specify the strategy for generating device names, passed to `nvidia-ctk cdi generate`. This will affect how you reference the device using `nvidia.com/gpu=` in the container runtime.

**Type:** `one of "index", "uuid", "type-index"`

**Default:**

```nix
"index"
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.disable-hooks`

List of hooks to disable when generating the CDI specification. Each hook name will be passed as `--disable-hook <hook-name>` to nvidia-ctk. Set to an empty list to disable no hooks.

**Type:** `list of non-empty string`

**Default:**

```nix
[
  "create-symlinks"
]
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.discovery-mode`

The mode to use when discovering the available entities.

**Type:** `one of "auto", "csv", "nvml", "wsl"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.extraArgs`

Extra arguments to be passed to nvidia-ctk.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.mount-nvidia-docker-1-directories`

Mount nvidia-docker-1 directories on containers: /usr/local/nvidia/lib and /usr/local/nvidia/lib64.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.mount-nvidia-executables`

Mount executables nvidia-smi, nvidia-cuda-mps-control, nvidia-cuda-mps-server, nvidia-debugdump, nvidia-powerd and nvidia-ctk on containers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.mounts`

Mounts to be added to every container under the Nvidia CDI profile.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.mounts.*.containerPath`

Container path.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.mounts.*.hostPath`

Host path.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.mounts.*.mountOptions`

Mount options.

**Type:** `list of string`

**Default:**

```nix
[
  "ro"
  "nosuid"
  "nodev"
  "bind"
]
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)

## `hardware.nvidia-container-toolkit.suppressNvidiaDriverAssertion`

Suppress the assertion for installing Nvidia driver. Useful in WSL where drivers are mounted from Windows, not provided by NixOS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/nvidia-container-toolkit](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/nvidia-container-toolkit)
