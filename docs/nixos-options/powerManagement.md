---
title: "powerManagement"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=powerManagement"
license: "MIT"
options: 12
---

# powerManagement

## `powerManagement.enable`

Whether to enable power management. This includes support for suspend-to-RAM and powersave features on laptops.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/config/power-management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/power-management.nix)

## `powerManagement.bootCommands`

Commands executed only once after initial boot. These commands are executed before `powerUpCommands`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.networkmanager}/bin/nmcli radio wifi on"
```

**Declared in:** [nixos/modules/config/power-management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/power-management.nix)

## `powerManagement.cpuFreqGovernor`

Configure the governor used to regulate the frequency of the available CPUs. By default, the kernel configures the performance governor, although this may be overwritten in your hardware-configuration.nix file.

Often used values: "ondemand", "powersave", "performance"

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ondemand"
```

**Declared in:** [nixos/modules/tasks/cpu-freq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/cpu-freq.nix)

## `powerManagement.cpufreq.max`

The maximum frequency the CPU will use. Defaults to the maximum possible.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
2200000
```

**Declared in:** [nixos/modules/tasks/cpu-freq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/cpu-freq.nix)

## `powerManagement.cpufreq.min`

The minimum frequency the CPU will use.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
800000
```

**Declared in:** [nixos/modules/tasks/cpu-freq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/cpu-freq.nix)

## `powerManagement.powerDownCommands`

Commands executed when the machine powers down. That is, they're executed both when the system shuts down and when it goes to suspend or hibernation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.hdparm}/sbin/hdparm -B 255 /dev/sda"
```

**Declared in:** [nixos/modules/config/power-management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/power-management.nix)

## `powerManagement.powerUpCommands`

Commands executed when the machine powers up. That is, they're executed both when the system first boots and when it resumes from suspend or hibernation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.powertop}/bin/powertop --auto-tune"
```

**Declared in:** [nixos/modules/config/power-management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/power-management.nix)

## `powerManagement.powertop.enable`

Whether to enable powertop auto tuning on startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/powertop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/powertop.nix)

## `powerManagement.powertop.postStart`

Shell commands executed after `powertop` is started.

This can be used to workaround problematic configurations. For example, you can retrigger an `udev` rule to disable power saving on unsupported USB devices:

```
services.udev.extraRules = '''
  # disable USB auto suspend for Logitech, Inc. G PRO Gaming Mouse
  ACTION=="bind", SUBSYSTEM=="usb", ATTR{idVendor}=="046d", ATTR{idProduct}=="c08c", TEST=="power/control", ATTR{power/control}="on"
''';
```

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ''${lib.getExe' config.systemd.package "udevadm"} trigger -c bind -s usb -a idVendor=046d -a idProduct=c08c
''
```

**Declared in:** [nixos/modules/tasks/powertop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/powertop.nix)

## `powerManagement.powertop.preStart`

Shell commands executed before `powertop` is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/tasks/powertop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/powertop.nix)

## `powerManagement.resumeCommands`

Commands executed after the system resumes from suspend-to-RAM.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.util-linux}/bin/rfkill unblock all"
```

**Declared in:** [nixos/modules/config/power-management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/power-management.nix)

## `powerManagement.scsiLinkPolicy`

SCSI link power management policy. The kernel default is "max_performance".

"med_power_with_dipm" is supported by kernel versions 4.15 and newer.

**Type:** `null or one of "min_power", "max_performance", "medium_power", "med_power_with_dipm"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/scsi-link-power-management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/scsi-link-power-management.nix)
