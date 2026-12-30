---
title: "services.smartd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.smartd"
license: "MIT"
options: 17
---

# services.smartd

## `services.smartd.enable`

Whether to enable smartd daemon from `smartmontools` package.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.autodetect`

Whenever smartd should monitor all devices connected to the machine at the time it's being started (the default).

Set to false to monitor the devices listed in [`services.smartd.devices`](#servicessmartddevices) only.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.defaults.autodetected`

Like [`services.smartd.defaults.monitored`](#servicessmartddefaultsmonitored), but for the autodetected devices.

**Type:** `strings concatenated with " "`

**Default:**

```nix
config.services.smartd.defaults.monitored
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.defaults.monitored`

Common default options for explicitly monitored (listed in [`services.smartd.devices`](#servicessmartddevices)) devices.

The default value turns on monitoring of all the things (see `man 5 smartd.conf`).

The example also turns on SMART Automatic Offline Testing on startup, and schedules short self-tests daily, and long self-tests weekly.

**Type:** `strings concatenated with " "`

**Default:**

```nix
"-a"
```

**Example:**

```nix
"-a -o on -s (S/../.././02|L/../../7/04)"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.devices`

List of devices to monitor.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    device = "/dev/sda";
  }
  {
    device = "/dev/sdb";
    options = "-d sat";
  }
]
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.devices.*.device`

Location of the device.

**Type:** `string`

**Example:**

```nix
"/dev/sda"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.devices.*.options`

Options that determine how smartd monitors the device.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Example:**

```nix
"-d sat"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.extraOptions`

Extra command-line options passed to the `smartd` daemon on startup.

(See `man 8 smartd`.)

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-A /var/log/smartd/"
  "--interval=3600"
]
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.mail.enable`

Whenever to send e-mail notifications.

**Type:** `boolean`

**Default:**

```nix
config.services.mail.sendmailSetuidWrapper != null
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.mail.mailer`

Sendmail-compatible binary to be used to send the messages.

You should probably enable `services.postfix` or some other MTA for this to work.

**Type:** `absolute path`

**Default:**

```nix
"/run/wrappers/bin/sendmail"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.mail.recipient`

Recipient of the notification messages.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.mail.sender`

Sender of the notification messages. Acts as the value of `email` in the emails' `From: ...` field.

**Type:** `string`

**Default:**

```nix
"root"
```

**Example:**

```nix
"example@domain.tld"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.systembus-notify.enable`

Whenever to send systembus-notify notifications.

WARNING: enabling this option (while convenient) should *not* be done on a machine where you do not trust the other users as it allows any other local user to DoS your session by spamming notifications.

To actually see the notifications in your GUI session, you need to have `systembus-notify` running as your user, which this option handles by enabling `services.systembus-notify`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.test`

Whenever to send a test notification on startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.wall.enable`

Whenever to send wall notifications to all users.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.x11.enable`

Whenever to send X11 xmessage notifications.

**Type:** `boolean`

**Default:**

```nix
config.services.xserver.enable
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)

## `services.smartd.notifications.x11.display`

DISPLAY to send X11 notifications to.

**Type:** `string`

**Default:**

```nix
":${toString config.services.xserver.display}"
```

**Declared in:** [nixos/modules/services/monitoring/smartd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/smartd.nix)
