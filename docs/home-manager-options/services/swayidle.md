---
title: "services.swayidle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/swayidle.html"
license: "MIT"
options: 13
---

# services.swayidle

## `services.swayidle.enable`

Whether to enable idle manager for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.package`

The swayidle package to use.

**Type:** `package`

**Default:**

```nix
pkgs.swayidle
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.events`

Run command on occurrence of a event.

**Type:** `(submodule) or (list of (attribute set)) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "before-sleep" = "${pkgs.swaylock}/bin/swaylock -fF";
  "lock" = "lock";
}
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.events.after-resume`

Command to run after resuming.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.events.before-sleep`

Command to run before suspending.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.events.lock`

Command to run when the logind session is locked.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.events.unlock`

Command to run when the logind session is unlocked.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.extraArgs`

Extra arguments to pass to swayidle.

**Type:** `list of string`

**Default:**

```nix
[
  "-w"
]
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.systemdTargets`

Systemd targets to bind to.

**Type:** `list of string`

**Default:**

```nix
[ config.wayland.systemd.target ]
```

**Example:**

```nix
[
  "sway-session.target"
]
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.timeouts`

List of commands to run after idle timeout.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { timeout = 60; command = "${pkgs.swaylock}/bin/swaylock -fF"; }
  { timeout = 90; command = "${pkgs.systemd}/bin/systemctl suspend"; }
]
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.timeouts.*.command`

Command to run after timeout seconds of inactivity.

**Type:** `string`

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.timeouts.*.resumeCommand`

Command to run when there is activity again.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)

## `services.swayidle.timeouts.*.timeout`

Timeout in seconds.

**Type:** `positive integer, meaning >0`

**Example:**

```nix
60
```

**Declared in:** [home-manager/modules/services/swayidle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayidle.nix)
