---
title: "services.ludusavi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/ludusavi.html"
license: "MIT"
options: 6
---

# services.ludusavi

## `services.ludusavi.enable`

Whether to enable Ludusavi game backup tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/ludusavi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ludusavi.nix)

## `services.ludusavi.package`

The ludusavi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ludusavi
```

**Declared in:** [home-manager/modules/services/ludusavi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ludusavi.nix)

## `services.ludusavi.backupNotification`

Send a notification message after a successful backup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/ludusavi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ludusavi.nix)

## `services.ludusavi.configFile`

Path to a Ludusavi `config.yaml`. Mutually exclusive with the `settings` option. See https://github.com/mtkennerly/ludusavi/blob/master/docs/help/configuration-file.md for available options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/ludusavi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ludusavi.nix)

## `services.ludusavi.frequency`

How often to run ludusavi. This value is passed to the systemd timer configuration as the onCalendar option. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Example:**

```nix
"*-*-* 8:00:00"
```

**Declared in:** [home-manager/modules/services/ludusavi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ludusavi.nix)

## `services.ludusavi.settings`

Ludusavi configuration as an attribute set. See https://github.com/mtkennerly/ludusavi#configuration-file for available options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
''
  {
    manifest.url = "https://raw.githubusercontent.com/mtkennerly/ludusavi-manifest/master/data/manifest.yaml";
    roots = [ ];
    backup.path = "$XDG_STATE_HOME/backups/ludusavi";
    restore.path = "$XDG_STATE_HOME/backups/ludusavi";
  }
''
```

**Example:**

```nix
{
  backup = {
    path = "~/.local/state/backups/ludusavi";
  };
  language = "en-US";
  restore = {
    path = "~/.local/state/backups/ludusavi";
  };
  roots = [
    {
      path = "~/.local/share/Steam";
      store = "steam";
    }
  ];
  theme = "light";
}
```

**Declared in:** [home-manager/modules/services/ludusavi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ludusavi.nix)
