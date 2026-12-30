---
title: "services.timesyncd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.timesyncd"
license: "MIT"
options: 4
---

# services.timesyncd

## `services.timesyncd.enable`

Enables the systemd NTP client daemon.

**Type:** `boolean`

**Default:**

```nix
!config.boot.isContainer
```

**Declared in:** [nixos/modules/system/boot/timesyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/timesyncd.nix)

## `services.timesyncd.fallbackServers`

The set of fallback NTP servers from which to synchronise.

Setting this option to an empty list will write `FallbackNTP=` to the `timesyncd.conf` file as opposed to setting this option to null which will remove `FallbackNTP=` entirely.

See [`timesyncd.conf(5)`](https://www.freedesktop.org/software/systemd/man/timesyncd.conf.html) for details.

**Type:** `null or (list of string)`

**Default:**

```nix
config.networking.timeServers
```

**Declared in:** [nixos/modules/system/boot/timesyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/timesyncd.nix)

## `services.timesyncd.servers`

The set of NTP servers from which to synchronise.

Setting this option to an empty list will write `NTP=` to the `timesyncd.conf` file as opposed to setting this option to null which will remove `NTP=` entirely.

See [`timesyncd.conf(5)`](https://www.freedesktop.org/software/systemd/man/timesyncd.conf.html) for details.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/timesyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/timesyncd.nix)

## `services.timesyncd.settings.Time`

Settings for systemd-timesyncd. See [`timesyncd.conf(5)`](https://www.freedesktop.org/software/systemd/man/timesyncd.conf.html) for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PollIntervalMaxSec = 180;
}
```

**Declared in:** [nixos/modules/system/boot/timesyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/timesyncd.nix)
