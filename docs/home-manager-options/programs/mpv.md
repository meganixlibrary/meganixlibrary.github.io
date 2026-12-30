---
title: "programs.mpv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mpv.html"
license: "MIT"
options: 11
---

# programs.mpv

## `programs.mpv.enable`

Whether to enable mpv.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.package`

The mpv package to use. Set programs.mpv.package to null if package is already provided

**Type:** `null or package`

**Default:**

```nix
pkgs.mpv
```

**Example:**

```nix
pkgs.mpv.override { mpv-unwrapped = pkgs.mpv-unwrapped.override { vapoursynthSupport = true; }; youtubeSupport = true; }
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.bindings`

Input configuration written to `$XDG_CONFIG_HOME/mpv/input.conf`. See `mpv(1)` for the full list of options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "Alt+0" = "set window-scale 0.5";
  WHEEL_DOWN = "seek -10";
  WHEEL_UP = "seek 10";
}
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.config`

Configuration written to `$XDG_CONFIG_HOME/mpv/mpv.conf`. See `mpv(1)` for the full list of options.

**Type:** `attribute set of (string or signed integer or boolean or floating point number or list of (string or signed integer or boolean or floating point number))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cache-default = 4000000;
  force-window = true;
  profile = "gpu-hq";
  ytdl-format = "bestvideo+bestaudio";
}
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.defaultProfiles`

Profiles to be applied by default. Options set by them are overridden by options set in [`programs.mpv.config`](#programsmpvconfig).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "gpu-hq"
]
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.extraInput`

Additional lines that are appended to `$XDG_CONFIG_HOME/mpv/input.conf`. See `mpv(1)` for the full list of options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  esc         quit                        #! Quit
  #           script-binding uosc/video   #! Video tracks
  # additional comments
''
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.extraMakeWrapperArgs`

Extra arguments passed to `makeWrapper` when wrapping mpv, for example to extend the wrapper's environment variables.

Requires the default [`programs.mpv.package`](#programsmpvpackage); cannot be used with a custom package or `package = null`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--prefix"
  "LD_LIBRARY_PATH"
  ":"
  (lib.makeLibraryPath [ pkgs.libaacs pkgs.libbluray ])
]
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.includes`

List of configuration files to include at the end of mpv.conf. Mpv accepts several useful [prefixes](https://mpv.io/manual/stable/#paths).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "~/path/to/config.inc"
  "~~/conditional.inc"
]
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.profiles`

Sub-configuration options for specific profiles written to `$XDG_CONFIG_HOME/mpv/mpv.conf`. See [`programs.mpv.config`](#programsmpvconfig) for more information.

**Type:** `attribute set of attribute set of (string or signed integer or boolean or floating point number or list of (string or signed integer or boolean or floating point number))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  fast = {
    vo = "vdpau";
  };
  "protocol.dvd" = {
    profile-desc = "profile for dvd:// streams";
    alang = "en";
  };
}
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.scriptOpts`

Script options added to `$XDG_CONFIG_HOME/mpv/script-opts/`. See `mpv(1)` for the full list of options of builtin scripts.

**Type:** `attribute set of attribute set of (string or signed integer or boolean or floating point number or list of (string or signed integer or boolean or floating point number))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  osc = {
    scalewindowed = 2.0;
    vidscale = false;
    visibility = "always";
  };
}
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)

## `programs.mpv.scripts`

List of scripts to use with mpv. Requires the default [`programs.mpv.package`](#programsmpvpackage); cannot be used with a custom package or `package = null`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.mpvScripts.mpris ]
```

**Declared in:** [home-manager/modules/programs/mpv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpv.nix)
