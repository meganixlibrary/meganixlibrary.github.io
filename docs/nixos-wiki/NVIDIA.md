---
title: "NVIDIA"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NVIDIA"
license: "MIT"
updated: "2026-12-20"
revision: 36095
categories: ["Video"]
aliases: ["Nvidia", "Nvidia Optimus"]
---

# NVIDIA

This page attempts to cover everything related to the use of NVIDIA GPUs on NixOS.

## Enabling

### Kernel modules from NVIDIA

Kernel modules from NVIDIA offer better performance than other alternatives, but make the system unfree by requiring proprietary userspace libraries that can interface with the kernel modules. Users that want to have a fully free and open-source system should use [Nouveau](NVIDIA.md#nouveau) instead.

To enable them, add `"nvidia"` to the list of enabled video drivers defined by the `services.xserver.videoDrivers` option.

> **Note:** Since driver version 560, you also will need to decide whether to use the open-source or proprietary modules by setting the `hardware.nvidia.open` option to either `true` or `false` respectively.
>
> Open-source kernel modules are preferred over and planned to steadily replace proprietary modules[^1], although they only support GPUs of the Turing architecture or newer (from GeForce RTX 20 series and GeForce GTX 16 series onwards). Blackwell and newer GPUs (including the GeForce RTX 50 series), as well as NVIDIA Grace Hopper systems, require open-source kernel modules. Proprietary kernel modules are not supported on these GPUs.
>
> Maxwell, Pascal and Volta GPUs require proprietary kernel modules and a [legacy driver branch](NVIDIA.md#legacy-branches)..
>
> Make sure to allow [unfree software](Unfree_software.md) even when using the open module as the user space part of the driver is still proprietary. Unfree NVIDIA packages include `nvidia-x11`, `nvidia-settings` and, when using proprietary kernel modules, `nvidia-kernel-modules`.

> **Note:** If you use a laptop with both integrated and dedicated GPUs, see [Hybrid graphics with PRIME](NVIDIA.md#hybrid-graphics-with-prime). The required configuration depends on your display server, compositor and how your displays are connected.

`configuration.nix`
```nix
{
  nixpkgs.config.allowUnfreePackages = [
    "nvidia-x11"
    "nvidia-settings"
    # "nvidia-kernel-modules" # If using proprietary kernel modules
  ];

  hardware.graphics.enable = true;
  services.xserver.videoDrivers = [ "nvidia" ];
  hardware.nvidia.open = true;  # see the note above
}
```

#### Driver branches

By default, NixOS uses the `stable` branch, which follows NVIDIA's production branch on x86-64 and AArch64. On 32-bit x86, it selects `legacy_390` instead.

The following branches are available:

- `stable`: the default branch.
- `production`: NVIDIA's production branch.
- `new_feature`: NVIDIA's new feature branch.
- `beta`: NVIDIA's beta branch.
- `latest`: whichever of `production` and `new_feature` has the higher version.
- `bleeding_edge`: whichever of `latest` and `beta` has the higher version.
- `vulkan_beta`: NVIDIA's Vulkan developer beta driver.

> **Note:** The beta and new feature branches are not necessarily newer than the production branch.

Since NixOS 26.05, you can select a branch using `hardware.nvidia.branch`:

`configuration.nix`
```nix
{
  hardware.nvidia.branch = "latest";
}
```

> **Note:** Setting `hardware.nvidia.package` explicitly overrides `hardware.nvidia.branch`.

All options can be found under the [NixOS options search](https://search.nixos.org/options?&query=hardware.nvidia.branch&type=options#show=option%253Ahardware.nvidia.branch).

#### Legacy branches

GPUs of the Volta architecture or older (including Pascal, meaning GeForce 1000 cards and older) are no longer supported by latest proprietary modules. Instead, users of these GPUs must use legacy branches that may still receive updates, as long as the GPUs themselves remain supported by NVIDIA. You can find which legacy branch you need to use by searching for your GPU model on [NVIDIA's official legacy driver support list](https://www.nvidia.com/en-us/drivers/unix/legacy-gpu/).

The last supported driver branch depends on the GPU architecture:

- Maxwell, Pascal and Volta: `legacy_580`
- Kepler: `legacy_470`
- Fermi: `legacy_390`

Some GPU models were released with different architectures under the same name. For example, the GeForce GTX 860M exists in both Kepler and Maxwell variants. If you are unsure, check the PCI device ID reported by `lspci -nn` against [NVIDIA's supported GPU list](https://download.nvidia.com/XFree86/Linux-x86_64/620.85.02/README/supportedchips.html).

> **Note:** Older driver branches may require an older Linux kernel. In current Nixpkgs, `legacy_390` is marked as broken on Linux 7.2 and newer, and `legacy_340` on Linux 6.19 and newer.

To use the legacy branch, simply set:

`configuration.nix`
```nix
{ ... }:
{
  # Last version that supports Maxwell to Volta GPUs
  hardware.nvidia.branch = "legacy_580";
  hardware.nvidia.open = false;
}
```

> **Warning:** For driver branches without open kernel modules, such as `legacy_470`, `legacy_390` and `legacy_340`, you must also accept NVIDIA's software license by setting `nixpkgs.config.nvidia.acceptLicense = true;`.

Nixpkgs does not endeavor to support all legacy branches since older, unmaintained legacy branches can become incompatible with newer kernel and X server versions, and at some point it becomes infeasible to patch them to cooperate with modern software. You can find the list of supported legacy branches under [in the Nixpkgs repository](https://github.com/NixOS/nixpkgs/blob/master/pkgs/os-specific/linux/nvidia-x11/default.nix).

### Nouveau

Nouveau is a set of free and open-source drivers for NVIDIA GPUs that provide 2D/3D acceleration for supported NVIDIA GPUs. Its performance can be considerably worse compared to NVIDIA's kernel modules, as it does not support reclocking (changing the GPU clock frequency on-demand) for many older NVIDIA GPUs. Turing and newer GPUs support automatic reclocking with NVIDIA's GSP firmware.[^2] Nevertheless it remains a viable option for users who want to avoid NVIDIA's proprietary userspace libraries, although some GPUs still require proprietary firmware for hardware acceleration.

Since Mesa 25.1, Turing and newer GPUs use [NVK](https://docs.mesa3d.org/drivers/nvk.html) for Vulkan and Zink over NVK for OpenGL by default.

Nouveau is enabled by default whenever graphics are enabled, and does not need any extra configuration.

`configuration.nix`
```nix
{
  hardware.graphics.enable = true;
}
```

## Configuring

### Power management

NVIDIA provides several separate power management features:

- `hardware.nvidia.powerManagement.enable`: enables NixOS integration for preserving video memory across suspend and hibernation.
- `hardware.nvidia.powerManagement.finegrained`: enables fine-grained runtime power management (RTD3), allowing supported GPUs to power down while idle. Requires PRIME offload.
- `hardware.nvidia.dynamicBoost.enable`: enables NVIDIA Dynamic Boost, which dynamically distributes power between the CPU and GPU on supported laptops.

For example, on a supported laptop already configured for [PRIME offload](NVIDIA.md#offload-mode):

`configuration.nix`
```nix
{
  hardware.nvidia.powerManagement = {
    enable = true;
    finegrained = true;
  };
}
```

> **Note:** Runtime power management and suspend/resume support are separate features. Enabling one does not require enabling the other.

#### Kernel suspend notifiers

Since driver version 595, NVIDIA's open kernel modules support kernel suspend notifiers, allowing the kernel to notify the driver of suspend and resume events directly instead of relying on separate systemd services.

NixOS defaults `hardware.nvidia.powerManagement.kernelSuspendNotifier` to `true` when using open kernel modules with driver version 595 or newer.

When this mechanism is used, the absence of `nvidia-suspend.service`, `nvidia-hibernate.service` and `nvidia-resume.service` is expected.

Recent open drivers, including the 620 series, also enable kernel suspend notifiers and automatic video memory preservation upstream by default.[^3]

#### Checking runtime power management

To check whether your NVIDIA GPU supports runtime power management and whether it is currently suspended, run the following commands. Replace `0000:01:00.0` with your GPU's PCI address as shown by `lspci -D`.

```console
$ cat /proc/driver/nvidia/gpus/0000:01:00.0/power
$ cat /sys/bus/pci/devices/0000:01:00.0/power/control
$ cat /sys/bus/pci/devices/0000:01:00.0/power/runtime_status
```

> **Note:** Even if the NVIDIA driver reports `Runtime D3 status: Enabled (fine-grained)`, the GPU may still be active. A value of `on` in `power/control` prevents runtime suspension, while `auto` allows it.

When the GPU is suspended, `power/runtime_status` reports `suspended`. Connected displays, running applications and other active PCI functions may prevent the GPU from powering down.

### Hybrid graphics with PRIME

Laptops often feature both an integrated GPU (iGPU) and a dedicated GPU (dGPU) in order to strike a balance between performance and power consumption by allowing the dGPU to be used for performance-intensive tasks such as gaming, video editing, 3D rendering, compute jobs, etc., leaving the iGPU to render common 2D elements like application windows and the desktop environment.

PRIME is a technology developed to facilitate the cooperation between the two GPUs and is critical for the laptop's graphical performance. Depending on your needs, you can configure PRIME in one of three modes, which have different tradeoffs in terms of performance and battery life.

#### Common setup

All PRIME configurations require setting the PCI bus IDs of the two GPUs. One easy way to do find their IDs is by running `lspci` from the `pciutils` package, and then finding devices that are classified as VGA controllers. After double checking that the listed devices are indeed your integrated and dedicated GPUs, you can then find the PCI IDs at the beginning of each line. Exact results may vary, but an example output might look like:

```console
$ nix shell nixpkgs#pciutils -c lspci -D -d ::03xx
0000:00:02.0 VGA compatible controller: Intel Corporation TigerLake-H GT1 [UHD Graphics] (rev 01)
0000:01:00.0 VGA compatible controller: NVIDIA Corporation GA106M [GeForce RTX 3060 Mobile / Max-Q] (rev a1)
```

Before putting them into your configuration, however, **they must first be reformatted** — assuming the bus address is `<domain>:<bus>:<device>.<func>`, convert all numbers from hexadecimal to decimal, then the formatted string is `PCI:<bus>@<domain>:<device>:<func>`. They can be set under `intelBusId`, `nvidiaBusId`, or `amdgpuBusId` in `hardware.nvidia.prime`, depending on the manufacturer of the GPU:

`configuration.nix`
```nix
{
  hardware.nvidia.prime = {
    intelBusId = "PCI:0@0:2:0";
    nvidiaBusId = "PCI:1@0:0:0";
    # amdgpuBusId = "PCI:5@0:0:0"; # If you have an AMD iGPU
  };
}
```

#### Offload mode

> **Note:** PRIME render offload is available since NixOS 20.09 and NVIDIA driver version 435.21. It is **incompatible** with sync mode. Powering down the GPU while idle additionally requires compatible hardware and runtime power management support.

Offload mode uses the iGPU for rendering by default, while allowing individual applications to use the dGPU. On supported hardware, the dGPU can also power down when idle using [runtime power management](NVIDIA.md#power-management). For example, you can run your laptop normally and it will use the energy-efficient iGPU all day, and then you can offload a game from Steam onto the dGPU to make the dGPU run that game only. For many, this is the most desirable option.

To enable offload mode, set the `hardware.nvidia.prime.offload.enable` option to `true`:

`configuration.nix`
```nix
{
  services.xserver.videoDrivers = [ "nvidia" ];

  hardware.nvidia.prime = {
    offload = {
      enable = true;
      enableOffloadCmd = true;
    };

    intelBusId = "PCI:0@0:2:0";
    nvidiaBusId = "PCI:1@0:0:0";
    # Use amdgpuBusId instead of intelBusId for AMD iGPUs
  };
}
```

NixOS automatically configures the `modesetting` X driver for Intel GPUs and `amdgpu` for AMD GPUs based on the configured bus IDs.

When you want to run a program on the dGPU, you only need to set a few environment variables for the driver to recognize that offload mode should be used. If `hardware.nvidia.prime.offload.enableOffloadCmd` is set to true, NixOS will generate a wrapper script named `nvidia-offload` that sets the right variables for you:

`nvidia-offload`
```bash
export __NV_PRIME_RENDER_OFFLOAD=1
export __NV_PRIME_RENDER_OFFLOAD_PROVIDER=NVIDIA-G0
export __GLX_VENDOR_LIBRARY_NAME=nvidia
export __VK_LAYER_NV_optimus=NVIDIA_only
exec "$@"
```

To verify which GPU is rendering OpenGL applications, use `glxinfo` from the `mesa-demos` package:

```console
$ glxinfo -B | grep 'OpenGL renderer'
$ nvidia-offload glxinfo -B | grep 'OpenGL renderer'
```

The first command should report your integrated GPU, while the second should report your NVIDIA GPU.

The wrapper can also be renamed, for example to match Arch Linux's `prime-run`:

`configuration.nix`
```nix
hardware.nvidia.prime.offload.offloadCmdMainProgram = "prime-run";
```

#### Sync mode

> **Note:** Sync mode is available **since NixOS 19.03 and NVIDIA driver version 390.67**, and is **incompatible** with both offload and reverse sync modes. Sync mode also requires using a desktop manager that respects the `services.xserver.displayManager.setupCommands` option, including LightDM, GDM and SDDM.

In sync mode, rendering is completely delegated to the dGPU, while the iGPU only displays the rendered framebuffers copied from the dGPU. Sync mode offers better performance and greatly reduces screen tearing, at the expense of higher power consumption since the dGPU will not go to sleep when not needed, as is the case in offload mode. Sync mode may also solve some issues with connecting a display in clamshell mode directly to the GPU.

To enable sync mode, set the `hardware.nvidia.prime.sync.enable` option to `true`:

`/etc/nixos/configuration.nix`
```nix
{
  hardware.nvidia.prime = {
    sync.enable = true;

    intelBusId = "PCI:0@0:2:0";
    nvidiaBusId = "PCI:1@0:0:0";
    # amdgpuBusId = "PCI:5@0:0:0"; # If you have an AMD iGPU
  };
}
```

#### Reverse sync mode

> **Note:** Reverse sync mode is available **since NixOS 23.05 and NVIDIA driver version 460.39** and is still an experimental, buggy feature[^4]. **Your mileage may vary.** Reverse sync mode is **incompatible** with sync mode and requires using a desktop manager that respects the `services.xserver.displayManager.setupCommands` option, including LightDM, GDM and SDDM.

In reverse sync mode, the iGPU renders the desktop while the dGPU provides access to displays connected directly to it, such as external HDMI or DisplayPort outputs.

Unlike regular sync mode, reverse sync can be combined with render offload. NixOS enables offload by default when reverse sync is enabled.

If you prefer to configure the display outputs manually using `xrandr`, set `hardware.nvidia.prime.reverseSync.setupCommands.enable = false;`.

To enable reverse sync mode, set the `hardware.nvidia.prime.reverseSync.enable` option to `true`:

`/etc/nixos/configuration.nix`
```nix
{
  hardware.nvidia.prime = {
    reverseSync.enable = true;

    intelBusId = "PCI:0@0:2:0";
    nvidiaBusId = "PCI:1@0:0:0";
    # amdgpuBusId = "PCI:5@0:0:0"; # If you have an AMD iGPU
  };
}
```

### Wayland

#### Requirements

Wayland requires DRM kernel mode setting (KMS). NixOS enables it by default for NVIDIA driver versions 535 and newer, so no additional configuration is normally necessary.

With driver versions 545 and newer, NixOS also enables framebuffer support (`nvidia-drm.fbdev=1`) when modesetting is enabled.

To enable modesetting explicitly:

`/etc/nixos/configuration.nix`
```nix
{
  hardware.nvidia.modesetting.enable = true;
}
```

#### Supported Compositors

- **GNOME (Wayland)**

Fully supported on recent drivers (≥ 535 recommended, ≥ 555 strongly recommended).

- **KDE Plasma (Wayland)**

Usable since Plasma 6 with recent NVIDIA drivers, though some issues may remain.

- **Hyprland**

Generally works with recent NVIDIA drivers, but support is not officially guaranteed. Regressions may occur after driver or compositor updates.

#### PRIME and Wayland

- PRIME **sync** and **reverse sync** modes are **X11-only** and do not work under Wayland.
- PRIME **render offload** can be used under Wayland. The compositor determines which GPU renders the desktop and manages display outputs.
- Configuring `services.xserver.videoDrivers` is still necessary to enable NVIDIA's drivers on NixOS, even when not running an X server.

#### Explicit sync

NVIDIA driver version 555 introduced explicit synchronization support, which helps reduce flickering and stuttering under Wayland. This also requires support from the compositor and, for X11 applications, Xwayland. For the best Wayland experience, recent NVIDIA drivers are strongly recommended.

## Tips and tricks

### Check nixos-hardware

The [nixos-hardware](https://github.com/NixOS/nixos-hardware) project attempts to provide configurations that address specific hardware quirks for different devices. It is possible that someone already wrote a hardware configuration for your device and that usually takes care of drivers. If so, follow the upstream documentation to enable the required modules.

### Multiple boot configurations

Imagine you have a laptop that you mostly use in clamshell mode (docked, connected to an external display and plugged into a charger) but that you sometimes use on the go.

In clamshell mode, using PRIME Sync is likely to lead to better performance, external display support, etc., at the cost of potentially (but not always) lower battery life. However, when using the laptop on the go, you may prefer to use offload mode.

NixOS supports "specialisations", which allow you to automatically generate different boot profiles when rebuilding your system. We can, for example, enable PRIME sync by default, but also create an "on-the-go" specialisation that disables PRIME sync and instead enables offload mode:

`/etc/nixos/configuration.nix`
```nix
{ lib, ... }:
{
  specialisation.on-the-go.configuration = {
    system.nixos.tags = [ "on-the-go" ];
    hardware.nvidia.prime = {
      offload = {
        enable = lib.mkForce true;
        enableOffloadCmd = lib.mkForce true;
      };
      sync.enable = lib.mkForce false;
    };
  };
}
```

(You can also add other settings here totally unrelated to NVIDIA, such as power profiles, etc.)

After rebuilding and rebooting, you'll see in your boot menu under each Generation an "on-the-go" option, which will let you boot into the on-the-go specialisation for that generation.

See also the [nixos-hardware](https://github.com/NixOS/nixos-hardware/blob/master/common/gpu/nvidia/prime.nix) implementation of a similar idea.

### Using GPUs on non-NixOS

If you're using Nix-packaged software on a non-NixOS system, you'll need a workaround to get everything up-and-running. The [nixGL project](https://github.com/guibou/nixGL) provides wrapper to use GL drivers on non-NixOS systems. You need to have GPU drivers installed on your distro (for kernel modules). With nixGL installed, you'll run `nixGL foobar` instead of  `foobar`.

Note that nixGL is not specific to NVIDIA GPUs, and should work with just about any GPU.

### CUDA and using your GPU for compute

See the [CUDA](CUDA.md) wiki page.

### Data center GPUs

NixOS provides dedicated support for NVIDIA data center drivers and Fabric Manager on systems using NVLink:

`configuration.nix`
```nix
{
  hardware.nvidia = {
    datacenter.enable = true;
    open = true;
  };
}
```

This selects the `dc` driver branch by default.

> **Warning:** DO NOT combine `hardware.nvidia.datacenter.enable` with `services.xserver.videoDrivers = [ "nvidia" ];`. These configurations are mutually exclusive.

Systems with fourth-generation NVSwitch hardware, such as DGX B200 and B300 systems, additionally require NVIDIA's NVLink Subnet Manager (NVLSM):

`configuration.nix`
```nix
hardware.nvidia.datacenter.nvswitch.enable = true;
```

Only enable this option on systems with the corresponding NVSwitch hardware, NOT ordinary NVLink bridges.

### Multi-Process Service (MPS)

[NVIDIA Multi-Process Service (MPS)](https://docs.nvidia.com/deploy/mps/index.html) allows multiple CUDA processes to share a single GPU context. NixOS does not provide a dedicated module for MPS. The following example starts the MPS control daemon automatically alongside NVIDIA’s persistence daemon:

`configuration.nix`
```nix
{ config, pkgs, ... }:
{
  hardware.nvidia.nvidiaPersistenced = true;

  systemd.services.nvidia-mps = {
    description = "NVIDIA CUDA Multi-Process Service";
    after = [ "nvidia-persistenced.service" ];
    requires = [ "nvidia-persistenced.service" ];
    wantedBy = [ "multi-user.target" ];
    path = [ config.hardware.nvidia.package.bin ];
    serviceConfig = {
      Type = "forking";
      ExecStart = "${config.hardware.nvidia.package.bin}/bin/nvidia-cuda-mps-control -d";
      ExecStop = "${pkgs.writeShellScript "nvidia-mps-stop" ''
        echo quit | ${config.hardware.nvidia.package.bin}/bin/nvidia-cuda-mps-control
      ''}";
      Restart = "on-failure";
      RestartSec = 5;
    };
  };
}
```

> **Warning:** The `path` option is required. The MPS control daemon uses `execlp` to spawn `nvidia-cuda-mps-server`, which must be in the service's `PATH`. Without it, the daemon appears to start normally but silently fails to spawn the server process. CUDA clients will receive Error 805 (`cudaErrorMpsConnectionFailed`).

To use MPS from [Docker](Docker.md) containers, the MPS pipe directory must be mounted and the host IPC namespace must be shared:

```yaml
services:
  gpu-worker:
    ipc: host
    volumes:
      - /tmp/nvidia-mps:/tmp/nvidia-mps
    environment:
      CUDA_MPS_PIPE_DIRECTORY: /tmp/nvidia-mps
```

### Running Specific NVIDIA Driver Versions

> **Note:** On a stable NixOS release, the default kernel may be too old for a newer driver, and the driver will then fail to build. In that case, switch to a newer kernel, for example `boot.kernelPackages = pkgs.linuxPackages_latest;` or a kernel from nixos-unstable. See **[using packages from unstable](FAQ.md#theres-an-updated-version-for-software-on-the-unstable-branch-but-i-use-stable-how-can-i-use-it)** and **[Linux kernel](Linux_kernel.md)**.

To pin a specific NVIDIA driver version, for example because the packaged driver fails to build against the newest kernel, build it yourself with `mkDriver`:

`/etc/nixos/nvidia.nix`
```nix
{ config, lib, ... }:
{
  hardware.nvidia.package = config.boot.kernelPackages.nvidiaPackages.mkDriver {
    version = "595.112.07";
    sha256_64bit = "sha256-Gjjs1Tii2mIypzMBhAY69Z6fyUbJCMylVb0HkJhIufA=";
    sha256_aarch64 = "sha256-7qQuOKX9xS/wpKa+bEOqsS2euJjJu182vl+6UU6bxR0=";
    openSha256 = "sha256-nQnXGCcvo4i7eGaVft3Xc9dRUPPH0v9Zi87cfI4i/Ys=";
    settingsSha256 = "sha256-2bWSou/9J3EojhSRXBol/+yGGu2XZ6EuCptb5qXHM14=";
    persistencedSha256 = "sha256-cGMEUXN7WPu822zZDLTSu6Owj8VXG4PNmhe9oKqMMKI=";
  };
}
```

To get the hashes for another version, run this script with the version as its argument (e.g. `./nvidia-hashes.sh 595.112.07`) and paste the output into your configuration:

```bash
#!/usr/bin/env bash
set -euo pipefail
v=${1:?usage: $0 <driver-version>}

prefetch() {
  nix --extra-experimental-features nix-command store prefetch-file --json "$@" \
    | sed -n 's/.*"hash":"\([^"]*\)".*/"\1"/p' | grep . || echo "lib.fakeHash"
}

nv=https://download.nvidia.com/XFree86
gh=https://github.com/NVIDIA

cat <<EOF
hardware.nvidia.package = config.boot.kernelPackages.nvidiaPackages.mkDriver {
  version = "$v";
  sha256_64bit = $(prefetch "$nv/Linux-x86_64/$v/NVIDIA-Linux-x86_64-$v.run");
  sha256_aarch64 = $(prefetch "$nv/Linux-aarch64/$v/NVIDIA-Linux-aarch64-$v.run");
  openSha256 = $(prefetch --unpack "$gh/open-gpu-kernel-modules/archive/$v.tar.gz");
  settingsSha256 = $(prefetch --unpack "$gh/nvidia-settings/archive/$v.tar.gz");
  persistencedSha256 = $(prefetch --unpack "$gh/nvidia-persistenced/archive/$v.tar.gz");
};
EOF
```

Any file that doesn't exist for that version, such as a missing aarch64 build, gets `lib.fakeHash` instead of a hash.

The script only works for regular releases. Vulkan beta and data center drivers come from different URLs and need a different set of hashes; for those, copy the approach used in [nixpkgs](https://github.com/NixOS/nixpkgs/blob/master/pkgs/os-specific/linux/nvidia-x11/default.nix).

## Troubleshooting

### Booting to text mode

If you encounter the problem of booting to text mode you might try adding the NVIDIA kernel module manually with:

```nix
boot.initrd.kernelModules = [ "nvidia" ];
boot.extraModulePackages = [ config.boot.kernelPackages.nvidia_x11 ];
```

### Screen tearing issues

First, try to switch to PRIME sync mode, as described above. If that doesn't work, try forcing a composition pipeline.

> **Note:** Forcing a full composition pipeline has been reported to reduce the performance of some OpenGL applications and may produce issues in WebGL. It also drastically increases the time the driver needs to clock down after load.

`/etc/nixos/configuration.nix`
```nix
hardware.nvidia.forceFullCompositionPipeline = true;
```

### Flickering with Picom

`~/.config/picom/picom.conf`
```conf
unredir-if-possible = false;
backend = "xrender"; # try "glx" if xrender doesn't help
vsync = true;
```

### Graphical corruption and system crashes on suspend/resume

`powerManagement.enable = true` can sometimes fix this, but is itself unstable and is known to cause suspend issues.

`hardware.nvidia.powerManagement.enable = true` can also sometimes fix this issue; it is `false` by default.

> **Note:** When the `hardware.nvidia.powerManagement.enable` option is enabled, the driver saves video memory to `/tmp` by default. If `/tmp` is backed by tmpfs (RAM) and the GPU VRAM usage exceeds the available space, the system will not resume and you will see a blank screen instead.
>
> To resolve this, redirect the temporary file to a storage location with sufficient capacity (e.g., `/var/tmp`) using kernel parameters:
>
> `configuration.nix`
> ```nix
> boot.kernelParams = [ "nvidia.NVreg_TemporaryFilePath=/var/tmp" ];
> ```

If you have a modern NVIDIA GPU (Turing <https://en.wikipedia.org/wiki/Turing_%28microarchitecture%29#Products_using_Turing> or later), you may also want to investigate the `hardware.nvidia.powerManagement.finegrained` option: <https://download.nvidia.com/XFree86/Linux-x86_64/460.73.01/README/dynamicpowermanagement.html>

[A potential fix](https://discourse.nixos.org/t/suspend-resume-cycling-on-system-resume/32322/12) that Interrupts the gnome-shell in time so it’s not trying to access the graphics hardware. [^5] The entire purpose is to manually "pause" the GNOME Shell process just before the system sleeps and "un-pause" it just after the system wakes up.

---

If you have graphical corruption upon waking from suspend, and the above causes the system to go back to sleep ~20-30 seconds after wakeup, the following may solve both issues:

`configuration.nix`
```nix
{
  # https://discourse.nixos.org/t/black-screen-after-suspend-hibernate-with-nvidia/54341/6
  # https://discourse.nixos.org/t/suspend-problem/54033/28
  systemd = {
    # Uncertain if this is still required or not.
    services.systemd-suspend.environment.SYSTEMD_SLEEP_FREEZE_USER_SESSIONS = "false";

    services."gnome-suspend" = {
      description = "suspend gnome shell";
      before = [
        "systemd-suspend.service"
        "systemd-hibernate.service"
        "nvidia-suspend.service"
        "nvidia-hibernate.service"
      ];
      wantedBy = [
        "systemd-suspend.service"
        "systemd-hibernate.service"
      ];
      serviceConfig = {
        Type = "oneshot";
        ExecStart = ''${pkgs.procps}/bin/pkill -f -STOP ${pkgs.gnome-shell}/bin/gnome-shell'';
      };
    };
    services."gnome-resume" = {
      description = "resume gnome shell";
      after = [
        "systemd-suspend.service"
        "systemd-hibernate.service"
        "nvidia-resume.service"
      ];
      wantedBy = [
        "systemd-suspend.service"
        "systemd-hibernate.service"
      ];
      serviceConfig = {
        Type = "oneshot";
        ExecStart = ''${pkgs.procps}/bin/pkill -f -CONT ${pkgs.gnome-shell}/bin/gnome-shell'';
      };
    };
  };

  # https://discourse.nixos.org/t/black-screen-after-suspend-hibernate-with-nvidia/54341/23
  hardware.nvidia.powerManagement.enable = true;
}
```

### Black screen or 'nothing works' on laptops

The kernel module`i915`for Intel or`amdgpu`for AMD may interfere with the NVIDIA driver. This may result in a black screen when switching to the virtual terminal, or when exiting the X session. A possible workaround is to disable the integrated GPU by blacklisting the module, using the following configuration option (see also <https://discourse.nixos.org/t/nvidia-gpu-and-i915-kernel-module/21307/3>):

```nix
# intel
boot.kernelParams = [ "module_blacklist=i915" ];
# AMD
boot.kernelParams = [ "module_blacklist=amdgpu" ];
```

### NVIDIA Docker Containers

See: [Docker#NVIDIA Docker Containers](Docker.md#nvidia-docker-containers)

## Disabling

### Kernel modules from NVIDIA

Normally, NVIDIA's kernel modules should be completely disabled by removing `"nvidia"` from `services.xserver.videoDrivers`. If that fails to work, you can also manually blacklist the corresponding kernel modules:

```nix
{
  boot.blacklistedKernelModules = [
    "nvidia"
    "nvidiafb"
    "nvidia-drm"
    "nvidia-uvm"
    "nvidia-modeset"
  ];
}
```

### Nouveau

Nouveau can be disabled by blacklisting the `nouveau` kernel module:

Note: This is done by default when using proprietary drivers

```nix
{
  boot.blacklistedKernelModules = [ "nouveau" ];
}
```

Note that disabling both NVIDIA kernel modules and Nouveau effectively disables the GPU entirely.

## Footnotes

[^1]: <https://developer.nvidia.com/blog/nvidia-transitions-fully-towards-open-source-gpu-kernel-modules/>
[^2]: <https://nouveau.freedesktop.org/PowerManagement.html>
[^3]: <https://download.nvidia.com/XFree86/Linux-x86_64/620.85.02/README/powermanagement.html>
[^4]: <https://forums.developer.nvidia.com/t/the-all-new-outputsink-feature-aka-reverse-prime/129828/67>
[^5]: <https://discourse.nixos.org/t/suspend-resume-cycling-on-system-resume/32322/12>

4\. <https://discourse.nixos.org/t/nvidia-open-breaks-hardware-acceleration/58770/1>
