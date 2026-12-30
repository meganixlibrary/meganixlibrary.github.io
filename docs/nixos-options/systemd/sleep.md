---
title: "systemd.sleep"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.sleep"
license: "MIT"
options: 1
---

# systemd.sleep

## `systemd.sleep.settings.Sleep`

Options for systemd sleep state logic. See [`sleep.conf.d(5)`](https://www.freedesktop.org/software/systemd/man/sleep.conf.d.html) man page for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HibernateDelaySec = "1h";
}
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)
