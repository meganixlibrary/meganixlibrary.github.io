---
title: "services.hddfancontrol"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hddfancontrol"
license: "MIT"
options: 7
---

# services.hddfancontrol

## `services.hddfancontrol.enable`

Whether to enable hddfancontrol daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)

## `services.hddfancontrol.package`

The hddfancontrol package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hddfancontrol
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)

## `services.hddfancontrol.settings`

Parameter-sets for each instance of hddfancontrol.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  harddrives = {
    disks = [
      "/dev/sda"
      "/dev/sdb"
      "/dev/sdc"
    ];
    pwmPaths = [
      "/sys/class/hwmon/hwmon1/pwm1:25:10"
    ];
    logVerbosity = "DEBUG";
  };
  ssddrives = {
    disks = [
      "/dev/sdd"
      "/dev/sde"
      "/dev/sdf"
    ];
    pwmPaths = [
      "/sys/class/hwmon/hwmon1/pwm2:25:10"
    ];
    extraArgs = [
      "--interval=30s"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)

## `services.hddfancontrol.settings.<drive-bay-name>.disks`

Drive(s) to get temperature from

Can also use command substitution to automatically grab all matching drives; such as all scsi (sas) drives

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/sda"
  "$(find /dev/disk/by-id -name \"scsi*\" -and -not -name \"*-part*\" -printf \"%p \")"
]
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)

## `services.hddfancontrol.settings.<drive-bay-name>.extraArgs`

Extra commandline arguments for hddfancontrol

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--min-fan-speed-prct=10"
  "--interval=1min"
]
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)

## `services.hddfancontrol.settings.<drive-bay-name>.logVerbosity`

Verbosity of the log level

**Type:** `one of "TRACE", "DEBUG", "INFO", "WARN", "ERROR"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)

## `services.hddfancontrol.settings.<drive-bay-name>.pwmPaths`

PWM filepath(s) to control fan speed (under /sys), followed by initial and fan-stop PWM values Can also use command substitution to ensure the correct hwmonX is selected on every boot

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/sys/class/hwmon/hwmon2/pwm1:30:10"
  "`echo /sys/devices/platform/nct6775.656/hwmon/hwmon[[:print:]]`/pwm4:80:20"
]
```

**Declared in:** [nixos/modules/services/hardware/hddfancontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/hddfancontrol.nix)
