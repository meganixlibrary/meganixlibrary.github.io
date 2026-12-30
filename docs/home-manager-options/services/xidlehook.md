---
title: "services.xidlehook"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/xidlehook.html"
license: "MIT"
options: 11
---

# services.xidlehook

## `services.xidlehook.enable`

Whether to enable xidlehook systemd service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.package`

The xidlehook package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xidlehook
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.detect-sleep`

Whether to enable detecting when the system wakes up from a suspended state and resetting the idle timer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.environment`

Extra environment variables to be exported in the script. These options are passed unescaped as `export name=value`.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  primary-display = "$(xrandr | awk '/ primary/{print $1}')";
}
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.not-when-audio`

Disable locking when audio is playing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.not-when-fullscreen`

Disable locking when a fullscreen application is in use.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.once`

Whether to enable running the program once and exiting.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.timers`

A set of commands to be executed after a specific idle timeout. The commands specified in `command` and `canceller` are passed escaped to the script. To use or re-use environment variables that are script-dependent, specify them in the `environment` section.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    delay = 60;
    command = "xrandr --output \"$PRIMARY_DISPLAY\" --brightness .1";
    canceller = "xrandr --output \"$PRIMARY_DISPLAY\" --brightness 1";
  }
  {
    delay = 120;
    command = "${pkgs.writeShellScript "my-script" ''
      # A complex script to run
    ''}";
  }
]
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.timers.*.canceller`

Command executed when the user becomes active again. This is only executed if the next timer has not been reached. Path to executables are accepted. The command is automatically escaped.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
${pkgs.libnotify}/bin/notify-send "Idle" "Resuming activity"
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.timers.*.command`

Command executed after the idle timeout is reached. Path to executables are accepted. The command is automatically escaped.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
${pkgs.libnotify}/bin/notify-send "Idle" "Sleeping in 1 minute"
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)

## `services.xidlehook.timers.*.delay`

Time before executing the command.

**Type:** `unsigned integer, meaning >=0`

**Example:**

```nix
60
```

**Declared in:** [home-manager/modules/services/xidlehook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xidlehook.nix)
