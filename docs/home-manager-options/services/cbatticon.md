---
title: "services.cbatticon"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/cbatticon.html"
license: "MIT"
options: 10
---

# services.cbatticon

## `services.cbatticon.enable`

Whether to enable cbatticon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.package`

The cbatticon package to use. Use `pkgs.batticonplus` for wayland support.

**Type:** `package`

**Default:**

```nix
pkgs.cbatticon
```

**Example:**

```nix
pkgs.batticonplus
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.batteryId`

ID of the battery to monitor. List with `cbatticon -p`. Defaults to the first entry in the list.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.commandCriticalLevel`

Command to execute when the critical battery level is reached.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  notify-send "battery critical!"
''
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.commandLeftClick`

Command to execute when left clicking on the tray icon.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.criticalLevelPercent`

Critical level percentage of the battery in percent (without the percent symbol).

**Type:** `null or integer between 0 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.hideNotification`

Hide the notification popups.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.iconType`

Icon type to display in the system tray.

**Type:** `null or one of "standard", "notification", "symbolic"`

**Default:**

```nix
null
```

**Example:**

```nix
"symbolic"
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.lowLevelPercent`

Low level percentage of the battery in percent (without the percent symbol).

**Type:** `null or integer between 0 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
20
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)

## `services.cbatticon.updateIntervalSeconds`

Number of seconds between updates of the battery information.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/cbatticon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cbatticon.nix)
