---
title: "services.earlyoom"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.earlyoom"
license: "MIT"
options: 11
---

# services.earlyoom

## `services.earlyoom.enable`

Whether to enable early out of memory killing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.enableDebugInfo`

Enable debugging messages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.enableNotifications`

Send notifications about killed processes via the system d-bus.

WARNING: enabling this option (while convenient) should *not* be done on a machine where you do not trust the other users as it allows any other local user to DoS your session by spamming notifications.

To actually see the notifications in your GUI session, you need to have `systembus-notify` running as your user, which this option handles by enabling `services.systembus-notify`.

See [README](https://github.com/rfjakob/earlyoom#notifications) for details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.package`

The earlyoom package to use.

**Type:** `package`

**Default:**

```nix
pkgs.earlyoom
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.extraArgs`

Extra command-line arguments to be passed to earlyoom. Each element in the value list will be escaped as an argument without further word-breaking.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-g"
  "--prefer"
  "(^|/)(java|chromium)$"
]
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.freeMemKillThreshold`

Minimum available memory (in percent) before sending SIGKILL. If unset, this defaults to half of `freeMemThreshold`.

See the description of [`services.earlyoom.freeMemThreshold`](#servicesearlyoomfreememthreshold).

**Type:** `null or integer between 1 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.freeMemThreshold`

Minimum available memory (in percent).

If the available memory falls below this threshold (and the analog is true for `freeSwapThreshold`) the killing begins. SIGTERM is sent first to the process that uses the most memory; then, if the available memory falls below `freeMemKillThreshold` (and the analog is true for `freeSwapKillThreshold`), SIGKILL is sent.

See [README](https://github.com/rfjakob/earlyoom#command-line-options) for details.

**Type:** `integer between 1 and 100 (both inclusive)`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.freeSwapKillThreshold`

Minimum free swap space (in percent) before sending SIGKILL. If unset, this defaults to half of `freeSwapThreshold`.

See the description of [`services.earlyoom.freeMemThreshold`](#servicesearlyoomfreememthreshold).

**Type:** `null or integer between 1 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.freeSwapThreshold`

Minimum free swap space (in percent) before sending SIGTERM.

See the description of [`services.earlyoom.freeMemThreshold`](#servicesearlyoomfreememthreshold).

**Type:** `integer between 1 and 100 (both inclusive)`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.killHook`

An absolute path to an executable to be run for each process killed. Some environment variables are available, see [README](https://github.com/rfjakob/earlyoom#notifications) and [the man page](https://github.com/rfjakob/earlyoom/blob/master/MANPAGE.md#-n-pathtoscript) for details.

WARNING: earlyoom is running in a sandbox with ProtectSystem="strict" by default, so filesystem write is also prohibited for the hook. If you want to change these protection rules, override the systemd service via `systemd.services.earlyoom.serviceConfig.ProtectSystem`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeShellScript "earlyoom-kill-hook" ''
  echo "Process $EARLYOOM_NAME ($EARLYOOM_PID) was killed" >> /path/to/log
''
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)

## `services.earlyoom.reportInterval`

Interval (in seconds) at which a memory report is printed (set to 0 to disable).

**Type:** `signed integer`

**Default:**

```nix
3600
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/system/earlyoom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/earlyoom.nix)
