---
title: "services.boinc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.boinc"
license: "MIT"
options: 5
---

# services.boinc

## `services.boinc.enable`

Whether to enable the BOINC distributed computing client. If this option is set to true, the boinc_client daemon will be run as a background service. The boinccmd command can be used to control the daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/computing/boinc/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/boinc/client.nix)

## `services.boinc.package`

The boinc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.boinc
```

**Example:**

```nix
boinc-headless
```

**Declared in:** [nixos/modules/services/computing/boinc/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/boinc/client.nix)

## `services.boinc.allowRemoteGuiRpc`

If set to true, any remote host can connect to and control this BOINC client (subject to password authentication). If instead set to false, only the hosts listed in `dataDir`/remote_hosts.cfg will be allowed to connect.

See also: <https://github.com/BOINC/boinc/wiki/Controlling_BOINC_remotely#remote-access>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/computing/boinc/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/boinc/client.nix)

## `services.boinc.dataDir`

The directory in which to store BOINC's configuration and data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/boinc"
```

**Declared in:** [nixos/modules/services/computing/boinc/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/boinc/client.nix)

## `services.boinc.extraEnvPackages`

Additional packages to make available in the environment in which BOINC will run. Common choices are:

- `pkgs.virtualbox`: The VirtualBox virtual machine framework. Required by some BOINC projects, such as ATLAS@home.

- `pkgs.ocl-icd`: OpenCL infrastructure library. Required by BOINC projects that use OpenCL, in addition to a device-specific OpenCL driver.

- `pkgs.linuxPackages.nvidia_x11`: Provides CUDA libraries. Required by BOINC projects that use CUDA. Note that this requires an NVIDIA graphics device to be present on the system.

  Also provides OpenCL drivers for NVIDIA GPUs; `pkgs.ocl-icd` is also needed in this case.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.virtualbox ]
```

**Declared in:** [nixos/modules/services/computing/boinc/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/boinc/client.nix)
