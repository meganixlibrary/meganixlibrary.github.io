---
title: "services.rsnapshot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rsnapshot"
license: "MIT"
options: 4
---

# services.rsnapshot

## `services.rsnapshot.enable`

Whether to enable rsnapshot backups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/rsnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/rsnapshot.nix)

## `services.rsnapshot.enableManualRsnapshot`

Whether to enable manual usage of the rsnapshot command with this module.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/rsnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/rsnapshot.nix)

## `services.rsnapshot.cronIntervals`

Periodicity at which intervals should be run by cron. Note that the intervals also have to exist in configuration as retain options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  daily = "50 21 * * *";
  hourly = "0 * * * *";
}
```

**Declared in:** [nixos/modules/services/backup/rsnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/rsnapshot.nix)

## `services.rsnapshot.extraConfig`

rsnapshot configuration option in addition to the defaults from rsnapshot and this module.

Note that tabs are required to separate option arguments, and directory names require trailing slashes.

The "extra" in the option name might be a little misleading right now, as it is required to get a functional configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  retains	hourly	24
  retain	daily	365
  backup	/home/	localhost/
''
```

**Declared in:** [nixos/modules/services/backup/rsnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/rsnapshot.nix)
