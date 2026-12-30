---
title: "programs.zk"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/zk.html"
license: "MIT"
options: 4
---

# programs.zk

## `programs.zk.enable`

Whether to enable zk.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zk.nix)

## `programs.zk.package`

The zk package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.zk
```

**Declared in:** [home-manager/modules/programs/zk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zk.nix)

## `programs.zk.exportNotebookDir`

Whether to export `ZK_NOTEBOOK_DIR` from `programs.zk.settings.notebook.dir`.

zk reads the default notebook from its configuration file, so this is only needed for programs that read the environment variable directly, such as editor plugins started outside a notebook directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zk.nix)

## `programs.zk.settings`

Configuration written to `$XDG_CONFIG_HOME/zk/config.toml`.

See <https://zk-org.github.io/zk/config/config.html> for available options and documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  extra = {
    author = "Mickaël";
  };
  note = {
    default-title = "Untitled";
    extension = "md";
    filename = "{{id}}-{{slug title}}";
    id-case = "lower";
    id-charset = "alphanum";
    id-length = 4;
    language = "en";
    template = "default.md";
  };
}
```

**Declared in:** [home-manager/modules/programs/zk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zk.nix)
