---
title: "services.automysqlbackup"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.automysqlbackup"
license: "MIT"
options: 3
---

# services.automysqlbackup

## `services.automysqlbackup.enable`

Whether to enable AutoMySQLBackup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/automysqlbackup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/automysqlbackup.nix)

## `services.automysqlbackup.calendar`

Configured when to run the backup service systemd unit (DayOfWeek Year-Month-Day Hour:Minute:Second).

**Type:** `string`

**Default:**

```nix
"01:15:00"
```

**Declared in:** [nixos/modules/services/backup/automysqlbackup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/automysqlbackup.nix)

## `services.automysqlbackup.settings`

automysqlbackup configuration. Refer to `${pkgs.automysqlbackup}/etc/automysqlbackup.conf` for details on supported values.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  db_names = [ "nextcloud" "matomo" ];
  table_exclude = [ "nextcloud.oc_users" "nextcloud.oc_whats_new" ];
  mailcontent = "log";
  mail_address = "admin@example.org";
}
```

**Declared in:** [nixos/modules/services/backup/automysqlbackup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/automysqlbackup.nix)
