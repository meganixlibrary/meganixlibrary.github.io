---
title: "programs.yt-dlp"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/yt-dlp.html"
license: "MIT"
options: 4
---

# programs.yt-dlp

## `programs.yt-dlp.enable`

Whether to enable yt-dlp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yt-dlp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yt-dlp.nix)

## `programs.yt-dlp.package`

The yt-dlp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yt-dlp
```

**Declared in:** [home-manager/modules/programs/yt-dlp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yt-dlp.nix)

## `programs.yt-dlp.extraConfig`

Extra configuration to add to `$XDG_CONFIG_HOME/yt-dlp/config`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  --update
  -F
''
```

**Declared in:** [home-manager/modules/programs/yt-dlp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yt-dlp.nix)

## `programs.yt-dlp.settings`

Configuration written to `$XDG_CONFIG_HOME/yt-dlp/config`.

Options must be specified in their "long form", for example, `update = true;` instead of `U = true;`. Short options can be specified in the `extraConfig` option. See <https://github.com/yt-dlp/yt-dlp#configuration> for explanation about possible values.

**Type:** `attribute set of (boolean or signed integer or string or list of (boolean or signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  color = [
    "stdout:no_color"
    "stderr:always"
  ];
  downloader = "aria2c";
  downloader-args = "aria2c:'-c -x8 -s8 -k1M'";
  embed-subs = true;
  embed-thumbnail = true;
  sub-langs = "all";
}
```

**Declared in:** [home-manager/modules/programs/yt-dlp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yt-dlp.nix)
