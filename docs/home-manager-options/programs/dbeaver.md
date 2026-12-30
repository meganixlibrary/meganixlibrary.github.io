---
title: "programs.dbeaver"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/dbeaver.html"
license: "MIT"
options: 4
---

# programs.dbeaver

## `programs.dbeaver.enable`

Whether to enable DBeaver, a universal database management tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/dbeaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dbeaver.nix)

## `programs.dbeaver.package`

The dbeaver-bin package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.dbeaver-bin
```

**Declared in:** [home-manager/modules/programs/dbeaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dbeaver.nix)

## `programs.dbeaver.dataSourcesSettings`

Configuration for DBeaver's `data-sources.json`. This file stores database connection definitions and is located at `General/.dbeaver/data-sources.json` in the DBeaver workspace.

See the [DBeaver documentation](https://dbeaver.com/docs/dbeaver/Admin-Manage-Connections/) for available connection options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  connections = {
    postgresql-local = {
      configuration = {
        database = "mydb";
        host = "localhost";
        port = "5432";
      };
      driver = "postgres-jdbc";
      name = "Local PostgreSQL";
      provider = "postgresql";
      save-password = false;
    };
  };
  folders = { };
}
```

**Declared in:** [home-manager/modules/programs/dbeaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dbeaver.nix)

## `programs.dbeaver.settings`

DBeaver workspace preferences. Each attribute set key corresponds to a preferences file name (without the `.prefs` extension) under `General/.settings/` in the DBeaver workspace. Each value is a set of key-value preference entries.

Files are generated with an `eclipse.preferences.version=1` header as required by the Eclipse platform.

Common plugin IDs include `org.jkiss.dbeaver.core`, `org.jkiss.dbeaver.model`, and `org.jkiss.dbeaver.ui`.

For examples: https://dbeaver.com/docs/dbeaver/Admin-Manage-Preferences/

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "org.jkiss.dbeaver.core" = {
    "ui.showSystemObjects" = "false";
    "ui.showUtilityObjects" = "false";
  };
  "org.jkiss.dbeaver.model" = {
    "read.expiration.period" = "10000";
  };
}
```

**Declared in:** [home-manager/modules/programs/dbeaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dbeaver.nix)
