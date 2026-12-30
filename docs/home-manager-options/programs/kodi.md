---
title: "programs.kodi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kodi.html"
license: "MIT"
options: 6
---

# programs.kodi

## `programs.kodi.enable`

Whether to enable Kodi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kodi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kodi.nix)

## `programs.kodi.package`

The kodi package to use. Can be used to specify extensions.

**Type:** `package`

**Default:**

```nix
pkgs.kodi
```

**Example:**

```nix
pkgs.kodi.withPackages (exts: [ exts.pvr-iptvsimple ])
```

**Declared in:** [home-manager/modules/programs/kodi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kodi.nix)

## `programs.kodi.addonSettings`

Attribute set with the plugin namespace as toplevel key and the plugins settings as lower level key/value pairs.

Kodi will still show the settings of plugins configured via this mechanism in the GUI and they appear to be mutable. This however is not the case and the settings will stay as specified via Home Manager.

**Type:** `null or (attribute set of attribute set of string)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  "service.xbmc.versioncheck" = {
    versioncheck_enable = "false";
  };
}
```

**Declared in:** [home-manager/modules/programs/kodi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kodi.nix)

## `programs.kodi.datadir`

Directory to store configuration and metadata.

**Type:** `absolute path`

**Default:**

```nix
"${config.home.homeDirectory}/.kodi"
```

**Example:**

```nix
"${config.xdg.dataHome}/kodi"
```

**Declared in:** [home-manager/modules/programs/kodi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kodi.nix)

## `programs.kodi.settings`

Configuration to write to the `advancedsettings.xml` file in kodis userdata directory. Settings specified here will be immutable from inside kodi and be hidden from the GUI settings dialog.

See <https://kodi.wiki/view/Advancedsettings.xml> as reference for how settings need to be specified.

The innermost attributes must be of type str.

**Type:** `null or attribute sets or lists of strings`

**Default:**

```nix
null
```

**Example:**

```nix
{
  videolibrary = {
    showemptytvshows = "true";
  };
}
```

**Declared in:** [home-manager/modules/programs/kodi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kodi.nix)

## `programs.kodi.sources`

Contents to populate the file `sources.xml` in kodis userdata directory.

See <https://kodi.wiki/view/Sources.xml> as reference for how sources need to be specified.

Kodi will still show the dialogs to modify sources in the GUI and they appear to be mutable. This however is not the case and the sources will stay as specified via Home Manager.

The innermost attributes must be of type str.

**Type:** `null or attribute sets or lists of strings`

**Default:**

```nix
null
```

**Example:**

```nix
{
  video = {
    default = "movies";
    source = [
      { name = "videos"; path = "/path/to/videos"; allowsharing = "true"; }
      { name = "movies"; path = "/path/to/movies"; allowsharing = "true"; }
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/kodi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kodi.nix)
