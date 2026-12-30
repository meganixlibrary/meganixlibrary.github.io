---
title: "services.waagent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.waagent"
license: "MIT"
options: 18
---

# services.waagent

## `services.waagent.enable`

Whether to enable Windows Azure Linux Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.package`

The waagent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.waagent
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.extraPackages`

Additional packages to add to the waagent `PATH`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.powershell ]
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings`

The waagent.conf configuration, see <https://learn.microsoft.com/en-us/azure/virtual-machines/extensions/agent-linux> for documentation.

**Type:** `open submodule of attribute set of (atom (bool, string, int or float) or null or a list of them or an attribute set of them)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.AutoUpdate.UpdateToLatestVersion`

Whether or not to enable auto-update of the Extension Handler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.HttpProxy.Host`

If you set http proxy, waagent will use is proxy to access the Internet.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.HttpProxy.Port`

If you set http proxy, waagent will use this proxy to access the Internet.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.Logs.Verbose`

If you set this option, log verbosity is boosted. Waagent logs to `/var/log/waagent.log` and uses the system logrotate functionality to rotate logs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.OS.EnableRDMA`

If enabled, the agent attempts to install and then load an RDMA kernel driver that matches the version of the firmware on the underlying hardware.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.OS.RootDeviceScsiTimeout`

Configures the SCSI timeout in seconds on the OS disk and data drives. If set to `null`, the system defaults are used.

**Type:** `null or signed integer`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.Provisioning.Agent`

Which provisioning agent to use.

**Type:** `one of "auto", "waagent", "cloud-init", "disabled"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.Provisioning.Enable`

Whether to enable provisioning functionality in the agent.

If provisioning is disabled, SSH host and user keys in the image are preserved and configuration in the Azure provisioning API is ignored.

Set to `false` if cloud-init is used for provisioning tasks.

**Type:** `boolean`

**Default:**

```nix
!config.services.cloud-init.enable
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.ResourceDisk.EnableSwap`

If enabled, the agent creates a swap file (`/swapfile`) on the resource disk and adds it to the system swap space.

This configuration has no effect if resource disk is managed by cloud-init.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.ResourceDisk.FileSystem`

The file system type for the resource disk. If the string is `X`, then `mkfs.X` should be present in the environment. You can add additional filesystem packages using `services.waagent.extraPackages`.

This configuration has no effect if resource disk is managed by cloud-init.

**Type:** `string`

**Default:**

```nix
"ext4"
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.ResourceDisk.Format`

If set to `true`, waagent formats and mounts the resource disk that the platform provides, unless the file system type in `ResourceDisk.FileSystem` is set to `ntfs`. The agent makes a single Linux partition (ID 83) available on the disk. This partition isn't formatted if it can be successfully mounted.

This configuration has no effect if resource disk is managed by cloud-init.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.ResourceDisk.MountOptions`

This option specifies disk mount options to be passed to the `mount -o` command. For more information, see the [`mount(8)`](https://man.archlinux.org/man/mount.8) manual page.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "nodev"
  "nosuid"
]
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.ResourceDisk.MountPoint`

This option specifies the path at which the resource disk is mounted. The resource disk is a temporary disk and might be emptied when the VM is deprovisioned.

This configuration has no effect if resource disk is managed by cloud-init.

**Type:** `string`

**Default:**

```nix
"/mnt/resource"
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)

## `services.waagent.settings.ResourceDisk.SwapSizeMB`

Specifies the size of the swap file in MiB (1024×1024 bytes).

This configuration has no effect if resource disk is managed by cloud-init.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/virtualisation/waagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waagent.nix)
