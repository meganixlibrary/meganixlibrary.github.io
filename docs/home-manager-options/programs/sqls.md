---
title: "programs.sqls"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sqls.html"
license: "MIT"
options: 3
---

# programs.sqls

## `programs.sqls.enable`

Whether to enable sqls, a SQL language server written in Go.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sqls.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sqls.nix)

## `programs.sqls.package`

The sqls package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.sqls
```

**Declared in:** [home-manager/modules/programs/sqls.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sqls.nix)

## `programs.sqls.settings`

Configuration written to `$XDG_CONFIG_HOME/sqls/config.yml`. See <https://github.com/lighttiger2505/sqls#db-configuration> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  connections = [
    {
      dataSourceName = "root:root@tcp(127.0.0.1:13306)/world";
      driver = "mysql";
    }
  ];
  lowercaseKeywords = true;
}
```

**Declared in:** [home-manager/modules/programs/sqls.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sqls.nix)
