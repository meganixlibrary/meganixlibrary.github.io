---
title: "programs.waveterm"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/waveterm.html"
license: "MIT"
options: 5
---

# programs.waveterm

## `programs.waveterm.enable`

Whether to enable waveterm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/waveterm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waveterm.nix)

## `programs.waveterm.package`

The waveterm package to use. Nixpkgs no longer provides Wave Terminal, so Home Manager installs a package only when this option is set.

**Type:** `null or package`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/waveterm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waveterm.nix)

## `programs.waveterm.bookmarks`

Bookmark definitions for WaveTerm. Details about the format and the options can be found here: <https://docs.waveterm.dev/config#webbookmarks-configuration>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "bookmark@claude" = {
    title = "Claude";
    url = "https://claude.ai";
  };
  "bookmark@github" = {
    title = "GitHub";
    url = "https://github.com";
  };
  "bookmark@google" = {
    title = "Google";
    url = "https://www.google.com";
  };
}
```

**Declared in:** [home-manager/modules/programs/waveterm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waveterm.nix)

## `programs.waveterm.settings`

Configuration settings for WaveTerm. All available options can be found here: <https://docs.waveterm.dev/config#configuration-keys>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "app:dismissarchitecturewarning" = false;
  "autoupdate:enabled" = false;
  "term:fontfamily" = "JuliaMono";
  "term:fontsize" = 12.0;
  "term:theme" = "my-custom-theme";
  "term:transparency" = 0.5;
  "window:bgcolor" = "#000000";
  "window:blur" = true;
  "window:opacity" = 0.5;
  "window:reducedmotion" = true;
  "window:showhelp" = false;
}
```

**Declared in:** [home-manager/modules/programs/waveterm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waveterm.nix)

## `programs.waveterm.themes`

User defined terminal themes. All the details about available options and format can be found here: <https://docs.waveterm.dev/config#terminal-theming>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default-dark = {
    background = "#00000077";
    black = "#757575";
    blue = "#85aacb";
    brightBlack = "#727272";
    brightBlue = "#9ab6cb";
    brightCyan = "#b7b8cb";
    brightGreen = "#a3dd97";
    brightMagenta = "#cc8ecb";
    brightRed = "#cc9d97";
    brightWhite = "#f0f0f0";
    brightYellow = "#cbcaaa";
    cmdtext = "#f0f0f0";
    cursorAccent = "";
    cyan = "#74a7cb";
    "display:name" = "Default Dark";
    "display:order" = 1;
    foreground = "#c1c1c1";
    gray = "#8b918a";
    green = "#76c266";
    magenta = "#cc72ca";
    red = "#cc685c";
    selectionBackground = "";
    white = "#c1c1c1";
    yellow = "#cbca9b";
  };
}
```

**Declared in:** [home-manager/modules/programs/waveterm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waveterm.nix)
