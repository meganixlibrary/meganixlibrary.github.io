---
title: "services.screen-locker"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/screen-locker.html"
license: "MIT"
options: 11
---

# services.screen-locker

## `services.screen-locker.enable`

Whether to enable screen locker for X session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.inactiveInterval`

Inactive time interval in minutes after which session will be locked. The minimum is 1 minute, and the maximum is 1 hour. If `xautolock.enable` is true, it will use this setting. See <https://linux.die.net/man/1/xautolock>. Otherwise, this will be used with `xset` to configure the X server's screensaver timeout.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.lockCmd`

Locker command to run.

**Type:** `string`

**Example:**

```nix
"\${pkgs.i3lock}/bin/i3lock -n -c 000000"
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.lockCmdEnv`

Environment variables to source a with the locker command (lockCmd).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "XSECURELOCK_PAM_SERVICE=xsecurelock"
]
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xautolock.enable`

Use xautolock for time-based locking.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xautolock.package`

The xautolock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xautolock
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xautolock.detectSleep`

Whether to reset xautolock timers when awaking from sleep. No effect if `xautolock.enable` is false.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xautolock.extraOptions`

Extra command-line arguments to pass to `xautolock`. No effect if `xautolock.enable` is false.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xss-lock.package`

The xss-lock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xss-lock
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xss-lock.extraOptions`

Extra command-line arguments to pass to `xss-lock`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)

## `services.screen-locker.xss-lock.screensaverCycle`

The X server's screensaver cycle value expressed as seconds. This will be used with `xset` to configure the cycle along with timeout.

**Type:** `signed integer`

**Default:**

```nix
600
```

**Declared in:** [home-manager/modules/services/screen-locker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/screen-locker.nix)
