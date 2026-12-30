---
title: "services.udiskie"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/udiskie.html"
license: "MIT"
options: 6
---

# services.udiskie

## `services.udiskie.enable`

Whether to enable the udiskie mount daemon.

Note, if you use NixOS then you must add `services.udisks2.enable = true` to your system configuration. Otherwise mounting will fail because the Udisk2 DBus service is not found.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/udiskie.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/udiskie.nix)

## `services.udiskie.package`

The udiskie package to use.

**Type:** `package`

**Default:**

```nix
pkgs.udiskie
```

**Declared in:** [home-manager/modules/services/udiskie.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/udiskie.nix)

## `services.udiskie.automount`

Whether to automatically mount new devices.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/udiskie.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/udiskie.nix)

## `services.udiskie.notify`

Whether to show pop-up notifications.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/udiskie.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/udiskie.nix)

## `services.udiskie.settings`

Configuration written to `$XDG_CONFIG_HOME/udiskie/config.yml`.

See <https://github.com/coldfix/udiskie/blob/master/doc/udiskie.8.txt#configuration> for the full list of options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  icon_names = {
    media = [
      "media-optical"
    ];
  };
  program_options = {
    tray = true;
    udisks_version = 2;
  };
}
```

**Declared in:** [home-manager/modules/services/udiskie.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/udiskie.nix)

## `services.udiskie.tray`

Whether to display tray icon.

The options are

- `always`

  Always show tray icon.

- `auto`

  Show tray icon only when there is a device available.

- `never`

  Never show tray icon.

**Type:** `one of "always", "auto", "never"`

**Default:**

```nix
"auto"
```

**Declared in:** [home-manager/modules/services/udiskie.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/udiskie.nix)
