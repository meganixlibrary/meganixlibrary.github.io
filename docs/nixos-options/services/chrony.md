---
title: "services.chrony"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.chrony"
license: "MIT"
options: 17
---

# services.chrony

## `services.chrony.enable`

Whether to synchronise your machine's time using chrony. Make sure you disable NTP if you enable this service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.enableMemoryLocking`

Whether to add the `-m` flag to lock memory.

**Type:** `boolean`

**Default:**

```nix
config.environment.memoryAllocator.provider != "graphene-hardened" && config.environment.memoryAllocator.provider != "graphene-hardened-light"
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.enableNTS`

Whether to enable Network Time Security authentication. Make sure it is supported by your selected NTP server(s).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.enableRTCTrimming`

Enable tracking of the RTC offset to the system clock and automatic trimming. See also [`services.chrony.autotrimThreshold`](#serviceschronyautotrimthreshold)

> **Note:** This is not compatible with the `rtcsync` directive, which naively syncs the RTC time every 11 minutes.
>
> Tracking the RTC drift will allow more precise timekeeping, especially on intermittently running devices, where the RTC is very relevant.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.package`

The chrony package to use.

**Type:** `package`

**Default:**

```nix
pkgs.chrony
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.autotrimThreshold`

Maximum estimated error threshold for the `rtcautotrim` command. When reached, the RTC will be trimmed. Only used when [`services.chrony.enableRTCTrimming`](#serviceschronyenablertctrimming) is enabled.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
30
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.directory`

Directory where chrony state is stored.

**Type:** `string`

**Default:**

```nix
"/var/lib/chrony"
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.dispatcherScript`

Whether to install the chrony NetworkManager dispatcher script to handle connectivity changes.

**Type:** `boolean`

**Default:**

```nix
config.networking.networkmanager.enable
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.extraConfig`

Extra configuration directives that should be added to `chrony.conf`

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.extraFlags`

Extra flags passed to the chronyd command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-s"
]
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.initstepslew.enabled`

DEPRECATED. Consider using `services.chrony.makestep` instead. Allow chronyd to make a rapid measurement of the system clock error at boot time, and to correct the system clock by stepping before normal operation begins.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.initstepslew.threshold`

The threshold of system clock error (in seconds) above which the clock will be stepped. If the correction required is less than the threshold, a slew is used instead.

**Type:** `floating point number or signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.makestep.enable`

Allow chronyd to step the system clock if the error is larger than the specified threshold.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.makestep.limit`

The maximum number of times the system clock will be stepped.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.makestep.threshold`

The threshold of system clock error (in seconds) above which the clock will be stepped. If the correction required is less than the threshold, a slew is used instead.

**Type:** `floating point number or signed integer`

**Default:**

```nix
0.1
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.serverOption`

Set option for server directives.

Use "iburst" to rapidly poll on startup. Recommended if your machine is consistently online.

Use "offline" to prevent polling on startup. Recommended if your machine boots offline or is otherwise frequently offline.

**Type:** `one of "iburst", "offline"`

**Default:**

```nix
"iburst"
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)

## `services.chrony.servers`

The set of NTP servers from which to synchronise.

**Type:** `list of string`

**Default:**

```nix
config.networking.timeServers
```

**Declared in:** [nixos/modules/services/networking/ntp/chrony.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/chrony.nix)
