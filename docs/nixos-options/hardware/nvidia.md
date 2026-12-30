---
title: "hardware.nvidia"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.nvidia"
license: "MIT"
options: 30
---

# hardware.nvidia

## `hardware.nvidia.enabled`

True if NVIDIA support is enabled

**Type:** `boolean` (read only)

**Default:**

`true` if NVIDIA support is enabled

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.package`

The NVIDIA driver package to use.

Prefer using [`hardware.nvidia.branch`](#hardwarenvidiabranch) when possible.

If you set this option, it is recommended to pick a package from `config.boot.kernelPackages.nvidiaPackages` so the driver build matches your configured kernel.

For custom versions, you can use `nvidiaPackages.mkDriver`; see `pkgs/os-specific/linux/nvidia-x11/default.nix` for examples.

**Type:** `package`

**Default:**

```nix
config.boot.kernelPackages.nvidiaPackages.${config.hardware.nvidia.branch}
```

**Example:**

```nix
config.boot.kernelPackages.nvidiaPackages.legacy_470
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.branch`

The branch of the NVIDIA driver to use.

Note: if [`hardware.nvidia.package`](#hardwarenvidiapackage) is set, it overrides this option.

Commonly interesting branches for end users:

- production, new_feature, beta: NVIDIA's official production / new feature / beta release branches.

- stable: The default; the highest stable version.

- latest: Whichever is newer of `production` and `new_feature`.

- bleeding_edge: Whichever is newer of `latest` and `beta`.

- legacy_580: The long-lived 580 series (LTSB), for GPUs that newer driver branches no longer support (often Maxwell through Volta; roughly GeForce GTX 9xx through 10xx, plus rare Volta cards like TITAN V).

- vulkan_beta: The Vulkan developer beta driver, for users interested in testing new Vulkan features.

**Type:** `` one of the available driver branches in `pkgs/os-specific/linux/nvidia-x11/default.nix` ``

**Default:**

```nix
if config.hardware.nvidia.datacenter.enable then "dc" else "stable"
```

**Example:**

```nix
"bleeding_edge"
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.datacenter.enable`

Whether to enable Data Center drivers for NVIDIA cards on a NVLink topology .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.datacenter.nvswitch.enable`

Whether to enable NVLSM (NVLink Subnet Manager) and NVSwitch fabric management for systems with 4th-generation NVSwitch silicon (e.g. B200 SXM).

This enables the nvidia-nvlsm service and configures nvidia-fabricmanager to use the management GUID discovered by NVLSM. Only enable this on nodes with NVSwitch silicon; running it on NVLink bridge-only systems can cause GPU instability (Xid 119).

NVLSM is required on DGX B200/B300, NVIDIA HGX B200/B300, and NVIDIA HGX B100 systems, which use 4th-generation NVSwitches. It originates from NVIDIA's InfiniBand Subnet Manager (OpenSM) and manages NVSwitch routing tables, LID assignment, and partition keys, while Fabric Manager handles GPU-side routing and NVLink configuration.

See the NVIDIA Fabric Manager User Guide for details: <https://docs.nvidia.com/datacenter/tesla/fabric-manager-user-guide/> Chapters: "Systems Using Fourth Generation NVSwitches" and "Getting Started with NVLink Subnet Manager". .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.datacenter.nvswitch.cudaPackages`

The CUDA package set to source nvlsm, libnvidia_nscq, and libnvsdm from. The NSCQ and NVSDM library versions in the selected package set `must` match the NVIDIA driver version in [`hardware.nvidia.package`](#hardwarenvidiapackage). A version mismatch between these user-space libraries and the kernel driver will cause NVLSM and Fabric Manager to fail.

The CUDA redist manifests bundle NSCQ/NVSDM versions that correspond to each CUDA release's associated driver. Use the package set whose NSCQ/NVSDM version matches your driver.

**Type:** `attribute set`

**Default:**

```nix
pkgs.cudaPackages
```

**Example:**

```nix
pkgs.cudaPackages
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.datacenter.nvswitch.settings`

User overrides for the NVLSM (NVLink Subnet Manager) configuration, applied on top of the `nvlsm.conf` that ships with the nvlsm package. Each key is written as a space-separated `key value` line; if a key already exists in the shipped config, its value is replaced, otherwise the line is appended.

The shipped `nvlsm.conf` already contains the correct defaults for 4th-generation NVSwitch systems (HGX B200/B300/B100) and is updated by NVIDIA across releases. Only set values here if you need to override a specific option.

NVLSM is derived from NVIDIA's InfiniBand Subnet Manager (OpenSM), so many options have the same semantics as their OpenSM counterparts. See the OpenSM manual for details: `man opensm` or <https://github.com/linux-rdma/opensm/blob/master/man/opensm.8.in>

NVIDIA Fabric Manager User Guide (for NVLSM-specific options): <https://docs.nvidia.com/datacenter/tesla/fabric-manager-user-guide/> Chapter: "Getting Started with NVLink Subnet Manager" → "NVLink Subnet Manager Configuration".

The `device_configuration_file` and `plugin_options` paths are patched automatically from the nvlsm package and should not normally need to be overridden.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.datacenter.settings`

Additional configuration options for fabricmanager.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{
  LOG_LEVEL=4;
  LOG_FILE_NAME="/var/log/fabricmanager.log";
  LOG_APPEND_TO_LOG=1;
  LOG_FILE_MAX_SIZE=1024;
  LOG_USE_SYSLOG=0;
  DAEMONIZE=1;
  BIND_INTERFACE_IP="127.0.0.1";
  STARTING_TCP_PORT=16000;
  FABRIC_MODE=0;
  FABRIC_MODE_RESTART=0;
  STATE_FILE_NAME="/var/tmp/fabricmanager.state";
  FM_CMD_BIND_INTERFACE="127.0.0.1";
  FM_CMD_PORT_NUMBER=6666;
  FM_STAY_RESIDENT_ON_FAILURES=0;
  ACCESS_LINK_FAILURE_MODE=0;
  TRUNK_LINK_FAILURE_MODE=0;
  NVSWITCH_FAILURE_MODE=0;
  ABORT_CUDA_JOBS_ON_FM_EXIT=1;
}
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.dynamicBoost.enable`

Whether to enable dynamic Boost balances power between the CPU and the GPU for improved performance on supported laptops using the nvidia-powerd daemon. For more information, see the NVIDIA docs, on Chapter 23. Dynamic Boost on Linux .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.forceFullCompositionPipeline`

Whether to enable forcefully the full composition pipeline. This sometimes fixes screen tearing issues. This has been reported to reduce the performance of some OpenGL applications and may produce issues in WebGL. It also drastically increases the time the driver needs to clock down after load .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.gsp.enable`

Whether to enable the GPU System Processor (GSP) on the video card .

**Type:** `boolean`

**Default:**

```nix
config.hardware.nvidia.open == true || lib.versionAtLeast config.hardware.nvidia.package.version "555"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.modesetting.enable`

Whether to enable kernel modesetting when using the NVIDIA proprietary driver.

Enabling this fixes screen tearing when using Optimus via PRIME (see [`hardware.nvidia.prime.sync.enable`](#hardwarenvidiaprimesyncenable). This is not enabled by default because it is not officially supported by NVIDIA and would not work with SLI.

Enabling this and using version 545 or newer of the proprietary NVIDIA driver causes it to provide its own framebuffer device, which can cause Wayland compositors to work when they otherwise wouldn't. .

**Type:** `boolean`

**Default:**

```nix
lib.versionAtLeast cfg.package.version "535"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.moduleParams`

Additional parameters to pass to the NVIDIA kernel module.

**Type:** `attribute set of attribute set of raw value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nvidia = {
    NVreg_RegistryDwords = "EnableBrightnessControl=1";
    NVreg_UsePageAttributeTable = 1;
  };
}
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.nvidiaPersistenced`

Whether to enable nvidia-persistenced a update for NVIDIA GPU headless mode, i.e. It ensures all GPUs stay awake even during headless mode .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.nvidiaSettings`

Whether to enable nvidia-settings, NVIDIA's GUI configuration tool .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.open`

Whether to enable the open source NVIDIA kernel module.

**Type:** `null or boolean`

**Default:**

```nix
if lib.versionOlder config.hardware.nvidia.package.version "560" then false else null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.powerManagement.enable`

Whether to enable experimental power management through systemd. For more information, see the NVIDIA docs, on Chapter 21. Configuring Power Management Support .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.powerManagement.finegrained`

Whether to enable experimental power management of PRIME offload. For more information, see the NVIDIA docs, on Chapter 22. PCI-Express Runtime D3 (RTD3) Power Management .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.powerManagement.kernelSuspendNotifier`

Whether to enable NVIDIA driver support for kernel suspend notifiers, which allows the driver to be notified of suspend and resume events by the kernel, rather than relying on systemd services. Requires NVIDIA driver version 595 or newer, and the open source kernel modules. .

**Type:** `boolean`

**Default:**

```nix
config.hardware.nvidia.open == true && lib.versionAtLeast config.hardware.nvidia.package.version "595"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.allowExternalGpu`

Whether to enable configuring X to allow external NVIDIA GPUs when using Prime \[Reverse\] sync optimus .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.amdgpuBusId`

Bus ID of the AMD APU. You can find it using lspci; for example if lspci shows the AMD APU at "0001:02:03.4", set this option to "PCI:2@1:3:4".

lspci might omit the PCI domain (0001 in above example) if it is zero. In which case, use "@0" instead.

Please be aware that this option takes decimal address while lspci reports hexadecimal address. So for device at domain "10000", use "@65536".

**Type:** `string matching the pattern ([[:print:]]+:[0-9]{1,3}(@[0-9]{1,10})?:[0-9]{1,2}:[0-9])?`

**Default:**

```nix
""
```

**Example:**

```nix
"PCI:4@0:0:0"
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.intelBusId`

Bus ID of the Intel GPU. You can find it using lspci; for example if lspci shows the Intel GPU at "0001:02:03.4", set this option to "PCI:2@1:3:4".

lspci might omit the PCI domain (0001 in above example) if it is zero. In which case, use "@0" instead.

Please be aware that this option takes decimal address while lspci reports hexadecimal address. So for device at domain "10000", use "@65536".

**Type:** `string matching the pattern ([[:print:]]+:[0-9]{1,3}(@[0-9]{1,10})?:[0-9]{1,2}:[0-9])?`

**Default:**

```nix
""
```

**Example:**

```nix
"PCI:0@0:2:0"
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.nvidiaBusId`

Bus ID of the NVIDIA GPU. You can find it using lspci; for example if lspci shows the NVIDIA GPU at "0001:02:03.4", set this option to "PCI:2@1:3:4".

lspci might omit the PCI domain (0001 in above example) if it is zero. In which case, use "@0" instead.

Please be aware that this option takes decimal address while lspci reports hexadecimal address. So for device at domain "10000", use "@65536".

**Type:** `string matching the pattern ([[:print:]]+:[0-9]{1,3}(@[0-9]{1,10})?:[0-9]{1,2}:[0-9])?`

**Default:**

```nix
""
```

**Example:**

```nix
"PCI:1@0:0:0"
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.offload.enable`

Whether to enable render offload support using the NVIDIA proprietary driver via PRIME.

If this is enabled, then the bus IDs of the NVIDIA and Intel/AMD GPUs have to be specified ([`hardware.nvidia.prime.nvidiaBusId`](#hardwarenvidiaprimenvidiabusid) and [`hardware.nvidia.prime.intelBusId`](#hardwarenvidiaprimeintelbusid) or [`hardware.nvidia.prime.amdgpuBusId`](#hardwarenvidiaprimeamdgpubusid)) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.offload.enableOffloadCmd`

Whether to enable adding a `nvidia-offload` convenience script to [`environment.systemPackages`](../environment.md#environmentsystempackages) for offloading programs to an nvidia device. To work, you must also enable [`hardware.nvidia.prime.offload.enable`](#hardwarenvidiaprimeoffloadenable) or [`hardware.nvidia.prime.reverseSync.enable`](#hardwarenvidiaprimereversesyncenable).

Example usage: `nvidia-offload sauerbraten_client`

This script can be renamed with [`hardware.nvidia.prime.offload.offloadCmdMainProgram`](#hardwarenvidiaprimeoffloadoffloadcmdmainprogram). .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.offload.offloadCmdMainProgram`

Specifies the CLI name of the [`hardware.nvidia.prime.offload.enableOffloadCmd`](#hardwarenvidiaprimeoffloadenableoffloadcmd) convenience script for offloading programs to an nvidia device.

**Type:** `string`

**Default:**

```nix
"nvidia-offload"
```

**Example:**

```nix
"prime-run"
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.reverseSync.enable`

Whether to enable NVIDIA Optimus support using the NVIDIA proprietary driver via reverse PRIME. If enabled, the Intel/AMD GPU will be used for all rendering, while enabling output to displays attached only to the NVIDIA GPU without a multiplexer.

Warning: This feature is relatively new, depending on your system this might work poorly. AMD support, especially so. See: <https://forums.developer.nvidia.com/t/the-all-new-outputsink-feature-aka-reverse-prime/129828>

Note that this option only has any effect if the "nvidia" driver is specified in [`services.xserver.videoDrivers`](../services/xserver.md#servicesxservervideodrivers), and it should preferably be the only driver there.

If this is enabled, then the bus IDs of the NVIDIA and Intel/AMD GPUs have to be specified ([`hardware.nvidia.prime.nvidiaBusId`](#hardwarenvidiaprimenvidiabusid) and [`hardware.nvidia.prime.intelBusId`](#hardwarenvidiaprimeintelbusid) or [`hardware.nvidia.prime.amdgpuBusId`](#hardwarenvidiaprimeamdgpubusid)).

If you enable this, you may want to also enable kernel modesetting for the NVIDIA driver ([`hardware.nvidia.modesetting.enable`](#hardwarenvidiamodesettingenable)) in order to prevent tearing.

Note that this configuration will only be successful when a display manager for which the [`services.xserver.displayManager.setupCommands`](../services/xserver/displayManager.md#servicesxserverdisplaymanagersetupcommands) option is supported is used .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.reverseSync.setupCommands.enable`

Whether to enable configure the display manager to be able to use the outputs attached to the NVIDIA GPU. Disable in order to configure the NVIDIA GPU outputs manually using xrandr. Note that this configuration will only be successful when a display manager for which the [`services.xserver.displayManager.setupCommands`](../services/xserver/displayManager.md#servicesxserverdisplaymanagersetupcommands) option is supported is used .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.prime.sync.enable`

Whether to enable NVIDIA Optimus support using the NVIDIA proprietary driver via PRIME. If enabled, the NVIDIA GPU will be always on and used for all rendering, while enabling output to displays attached only to the integrated Intel/AMD GPU without a multiplexer.

Note that this option only has any effect if the "nvidia" driver is specified in [`services.xserver.videoDrivers`](../services/xserver.md#servicesxservervideodrivers), and it should preferably be the only driver there.

If this is enabled, then the bus IDs of the NVIDIA and Intel/AMD GPUs have to be specified ([`hardware.nvidia.prime.nvidiaBusId`](#hardwarenvidiaprimenvidiabusid) and [`hardware.nvidia.prime.intelBusId`](#hardwarenvidiaprimeintelbusid) or [`hardware.nvidia.prime.amdgpuBusId`](#hardwarenvidiaprimeamdgpubusid)).

If you enable this, you may want to also enable kernel modesetting for the NVIDIA driver ([`hardware.nvidia.modesetting.enable`](#hardwarenvidiamodesettingenable)) in order to prevent tearing.

Note that this configuration will only be successful when a display manager for which the [`services.xserver.displayManager.setupCommands`](../services/xserver/displayManager.md#servicesxserverdisplaymanagersetupcommands) option is supported is used .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)

## `hardware.nvidia.videoAcceleration`

Whether to enable video acceleration (VA-API).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/nvidia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/nvidia.nix)
