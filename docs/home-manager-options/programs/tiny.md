---
title: "programs.tiny"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tiny.html"
license: "MIT"
options: 3
---

# programs.tiny

## `programs.tiny.enable`

Whether to enable tiny, a TUI IRC client written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tiny.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tiny.nix)

## `programs.tiny.package`

The tiny package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tiny
```

**Declared in:** [home-manager/modules/programs/tiny.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tiny.nix)

## `programs.tiny.settings`

Configuration written to `$XDG_CONFIG_HOME/tiny/config.yml`. See <https://github.com/osa1/tiny/blob/master/crates/tiny/config.yml> for the default configuration.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  servers = [
    {
      addr = "irc.libera.chat";
      port = 6697;
      tls = true;
      realname = "John Doe";
      nicks = [ "tinyuser" ];
    }
  ];
  defaults = {
    nicks = [ "tinyuser" ];
    realname = "John Doe";
    join = [];
    tls = true;
  };
};
```

**Declared in:** [home-manager/modules/programs/tiny.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tiny.nix)
