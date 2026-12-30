---
title: "systemd.settings"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.settings"
license: "MIT"
options: 1
---

# systemd.settings

## `systemd.settings.Manager`

Options for the global systemd service manager. See [`systemd-system.conf(5)`](https://www.freedesktop.org/software/systemd/man/systemd-system.conf.html) man page for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{
  DefaultIOAccounting = true;
  DefaultIPAccounting = true;
}
```

**Example:**

```nix
{
  KExecWatchdogSec = "5min";
  RebootWatchdogSec = "10min";
  RuntimeWatchdogSec = "30s";
  WatchdogDevice = "/dev/watchdog";
}
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)
