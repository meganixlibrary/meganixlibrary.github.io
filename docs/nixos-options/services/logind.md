---
title: "services.logind"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.logind"
license: "MIT"
options: 3
---

# services.logind

## `services.logind.enable`

Whether to enable the `systemd-logind` login service.

**Type:** `boolean`

**Default:**

```nix
config.systemd.package.withLogind
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/logind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/logind.nix)

## `services.logind.settings.Login`

Settings option for systemd-logind. See [`logind.conf(5)`](https://www.freedesktop.org/software/systemd/man/logind.conf.html) for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HandleLidSwitch = "ignore";
  KillUserProcesses = false;
}
```

**Declared in:** [nixos/modules/system/boot/systemd/logind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/logind.nix)

## `services.logind.settings.Login.KillUserProcesses`

Specifies whether the processes of a user should be killed when the user logs out. If true, the scope unit corresponding to the session and all processes inside that scope will be terminated. If false, the scope is "abandoned" (see [`systemd.scope(5)`](https://www.freedesktop.org/software/systemd/man/systemd.scope.html)), and processes are not killed.

See [`logind.conf(5)`](https://www.freedesktop.org/software/systemd/man/logind.conf.html) for more details.

Defaulted to false in nixpkgs because many tools that rely on persistent user processes—like `tmux`, `screen`, `mosh`, `VNC`, `nohup`, and more — would break by the systemd-default behavior.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/systemd/logind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/logind.nix)
