---
title: "xdg"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/xdg.html"
license: "MIT"
options: 100
---

# xdg

## `xdg.enable`

Whether to enable management of XDG base directories.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.autostart.enable`

Whether to enable creation of XDG autostart entries.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg/autostart.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/autostart.nix)

## `xdg.autostart.entries`

Paths to desktop files that should be linked to `XDG_CONFIG_HOME/autostart`

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "${pkgs.evolution}/share/applications/org.gnome.Evolution.desktop"
]
```

**Declared in:** [home-manager/modules/misc/xdg/autostart.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/autostart.nix)

## `xdg.autostart.readOnly`

Make `XDG_CONFIG_HOME/autostart` a symlink to a readonly directory so that programs cannot install arbitrary autostart services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg/autostart.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/autostart.nix)

## `xdg.binHome`

Absolute path to directory holding user-specific executables.

Sets `XDG_BIN_HOME` for the user if `xdg.enable` is set `true`.

**Type:** `absolute path`

**Default:**

```nix
"~/.local/bin"
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile`

Attribute set of files to link into the user's XDG cache home.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.enable`

Whether this file should be generated. This option allows specific files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.executable`

Set the execute bit. If `null`, defaults to the mode of the `source` file or to `false` for files created through the `text` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.force`

Whether the target path should be unconditionally replaced by the managed file source. Warning, this will silently delete the target regardless of whether it is a file or link.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.ignorelinks`

When `recursive` is enabled, adds the `-ignorelinks` flag to lndir.

It causes lndir to not treat symbolic links in the source directory specially. The link created in the target directory will point back to the corresponding symbolic link in the source directory. If that link points to a directory, the resulting target will be a link to the source tree's symlink rather than a recursively linked directory tree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.onChange`

Shell commands to run when file has changed between generations. The script will be run *after* the new files have been linked into place.

Note, this code is always run when `recursive` is enabled.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.recursive`

If the file source is a directory, then this option determines whether the directory should be recursively linked to the target location. This option has no effect if the source is a file.

If `false` (the default) then the target will be a symbolic link to the source directory. If `true` then the target will be a directory structure matching the source's but whose leaves are symbolic links to the files of the source directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.source`

Path of the source file or directory. If [`xdg.cacheFile.<name>.text`](#xdgcachefilenametext) is non-null then this option will automatically point to a file containing that text.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.target`

Path to target file relative to `xdg.cacheHome`.

**Type:** `non-empty string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheFile.<name>.text`

Text of the file. If this option is null then [`xdg.cacheFile.<name>.source`](#xdgcachefilenamesource) must be set.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.cacheHome`

Absolute path to directory holding application caches.

Sets `XDG_CACHE_HOME` for the user if `xdg.enable` is set `true`.

**Type:** `absolute path`

**Default:**

```nix
"~/.cache"
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile`

Attribute set of files to link into the user's XDG configuration home.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.enable`

Whether this file should be generated. This option allows specific files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.executable`

Set the execute bit. If `null`, defaults to the mode of the `source` file or to `false` for files created through the `text` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.force`

Whether the target path should be unconditionally replaced by the managed file source. Warning, this will silently delete the target regardless of whether it is a file or link.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.ignorelinks`

When `recursive` is enabled, adds the `-ignorelinks` flag to lndir.

It causes lndir to not treat symbolic links in the source directory specially. The link created in the target directory will point back to the corresponding symbolic link in the source directory. If that link points to a directory, the resulting target will be a link to the source tree's symlink rather than a recursively linked directory tree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.onChange`

Shell commands to run when file has changed between generations. The script will be run *after* the new files have been linked into place.

Note, this code is always run when `recursive` is enabled.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.recursive`

If the file source is a directory, then this option determines whether the directory should be recursively linked to the target location. This option has no effect if the source is a file.

If `false` (the default) then the target will be a symbolic link to the source directory. If `true` then the target will be a directory structure matching the source's but whose leaves are symbolic links to the files of the source directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.source`

Path of the source file or directory. If [`xdg.configFile.<name>.text`](#xdgconfigfilenametext) is non-null then this option will automatically point to a file containing that text.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.target`

Path to target file relative to `xdg.configHome`.

**Type:** `non-empty string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configFile.<name>.text`

Text of the file. If this option is null then [`xdg.configFile.<name>.source`](#xdgconfigfilenamesource) must be set.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.configHome`

Absolute path to directory holding application configurations.

Sets `XDG_CONFIG_HOME` for the user if `xdg.enable` is set `true`.

**Type:** `absolute path`

**Default:**

```nix
"~/.config"
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile`

Attribute set of files to link into the user's XDG data home.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.enable`

Whether this file should be generated. This option allows specific files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.executable`

Set the execute bit. If `null`, defaults to the mode of the `source` file or to `false` for files created through the `text` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.force`

Whether the target path should be unconditionally replaced by the managed file source. Warning, this will silently delete the target regardless of whether it is a file or link.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.ignorelinks`

When `recursive` is enabled, adds the `-ignorelinks` flag to lndir.

It causes lndir to not treat symbolic links in the source directory specially. The link created in the target directory will point back to the corresponding symbolic link in the source directory. If that link points to a directory, the resulting target will be a link to the source tree's symlink rather than a recursively linked directory tree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.onChange`

Shell commands to run when file has changed between generations. The script will be run *after* the new files have been linked into place.

Note, this code is always run when `recursive` is enabled.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.recursive`

If the file source is a directory, then this option determines whether the directory should be recursively linked to the target location. This option has no effect if the source is a file.

If `false` (the default) then the target will be a symbolic link to the source directory. If `true` then the target will be a directory structure matching the source's but whose leaves are symbolic links to the files of the source directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.source`

Path of the source file or directory. If [`xdg.dataFile.<name>.text`](#xdgdatafilenametext) is non-null then this option will automatically point to a file containing that text.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.target`

Path to target file relative to \<varname>xdg.dataHome\</varname>.

**Type:** `non-empty string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataFile.<name>.text`

Text of the file. If this option is null then [`xdg.dataFile.<name>.source`](#xdgdatafilenamesource) must be set.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.dataHome`

Absolute path to directory holding application data.

Sets `XDG_DATA_HOME` for the user if `xdg.enable` is set `true`.

**Type:** `absolute path`

**Default:**

```nix
"~/.local/share"
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.desktopEntries`

Desktop Entries allow applications to be shown in your desktop environment's app launcher.

You can define entries for programs without entries or override existing entries.

See <https://specifications.freedesktop.org/desktop-entry-spec/latest/recognized-keys.html> for more information on options.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  firefox = {
    categories = [
      "Network"
      "WebBrowser"
    ];
    exec = "firefox %U";
    genericName = "Web Browser";
    mimeType = [
      "text/html"
      "text/xml"
    ];
    name = "Firefox";
    terminal = false;
  };
}
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.actions`

The set of actions made available to application launchers.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "New Window" = {
    exec = "${pkgs.firefox}/bin/firefox --new-window %u";
  };
}
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.actions.<name>.exec`

Program to execute, possibly with arguments.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.actions.<name>.icon`

Icon to display in file manager, menus, etc.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.actions.<name>.name`

Name of the action.

**Type:** `string`

**Default:**

```nix
<name>
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.categories`

Categories in which the entry should be shown in a menu.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.comment`

Tooltip for the entry.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.exec`

Program to execute, possibly with arguments.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.genericName`

Generic name of the application.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.icon`

Icon to display in file manager, menus, etc.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.mimeType`

The MIME type(s) supported by this application.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.name`

Specific name of the application.

**Type:** `string`

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.noDisplay`

Means "this application exists, but don't display it in the menus". This can be useful to e.g. associate this application with MIME types.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.prefersNonDefaultGPU`

If true, the application prefers to be run on a more powerful discrete GPU if available.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.settings`

Extra key-value pairs to add to the `[Desktop Entry]` section. This may override other values.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DBusActivatable = "false";
  Keywords = "calc;math";
}
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.startupNotify`

If true, it is KNOWN that the application will send a "remove" message when started with the `DESKTOP_STARTUP_ID` environment variable set. If false, it is KNOWN that the application does not work with startup notification at all.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.terminal`

Whether the program runs in a terminal window.

**Type:** `null or boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.desktopEntries.<name>.type`

The type of the desktop entry.

**Type:** `one of "Application", "Link", "Directory"`

**Default:**

```nix
"Application"
```

**Declared in:** [home-manager/modules/misc/xdg/desktop-entries.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/desktop-entries.nix)

## `xdg.localBinInPath`

Whether to add [`xdg.binHome`](#xdgbinhome) to `PATH` when [`xdg.enable`](#xdgenable) is enabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.mime.enable`

Whether to install programs and files to support the XDG Shared MIME-info specification and XDG MIME Applications specification at <https://specifications.freedesktop.org/shared-mime-info-spec/shared-mime-info-spec-latest.html> and <https://specifications.freedesktop.org/mime-apps-spec/mime-apps-spec-latest.html>, respectively.

**Type:** `boolean`

**Default:**

```nix
true if host platform is Linux, false otherwise
```

**Declared in:** [home-manager/modules/misc/xdg/mime.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime.nix)

## `xdg.mime.desktopFileUtilsPackage`

The desktop-file-utils package to use. Used when running update-desktop-database.

**Type:** `package`

**Default:**

```nix
pkgs.desktop-file-utils
```

**Declared in:** [home-manager/modules/misc/xdg/mime.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime.nix)

## `xdg.mime.sharedMimeInfoPackage`

The shared-mime-info package to use. Used when running update-mime-database.

**Type:** `package`

**Default:**

```nix
pkgs.shared-mime-info
```

**Declared in:** [home-manager/modules/misc/xdg/mime.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime.nix)

## `xdg.mimeApps.enable`

Whether to manage `$XDG_CONFIG_HOME/mimeapps.list`.

The generated file is read-only.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg/mime-apps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime-apps.nix)

## `xdg.mimeApps.associations.added`

Defines additional associations of applications with mimetypes, as if the .desktop file was listing this mimetype in the first place.

Keys ending in `*` are treated as prefix globs. They are expanded against all MIME types known to the shared-mime-info database before being written to `mimeapps.list`. Exact keys take precedence over glob matches, e.g., `"text/html"` overrides `"text/*"`.

**Type:** `attribute set of ((list of string) or ((list of string) or string) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "image/*" = "foo5.desktop";
  mimetype1 = [
    "foo1.desktop"
    "foo2.desktop"
    "foo3.desktop"
  ];
  mimetype2 = "foo4.desktop";
}
```

**Declared in:** [home-manager/modules/misc/xdg/mime-apps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime-apps.nix)

## `xdg.mimeApps.associations.removed`

Removes associations of applications with mimetypes, as if the .desktop file was *not* listing this mimetype in the first place.

Keys ending in `*` are treated as prefix globs. They are expanded against all MIME types known to the shared-mime-info database before being written to `mimeapps.list`.

**Type:** `attribute set of ((list of string) or ((list of string) or string) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mimetype1 = "foo5.desktop";
  "text/*" = "foo6.desktop";
}
```

**Declared in:** [home-manager/modules/misc/xdg/mime-apps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime-apps.nix)

## `xdg.mimeApps.defaultApplicationPackages`

Packages whose `.desktop` files will be used to establish default mimetype associations.

These associations are appended to the associations in [`xdg.mimeApps.defaultApplications`](#xdgmimeappsdefaultapplications). If multiple packages associate with the same mime type, then the priority among them is determined by their order in the list.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  <derivation eog-50.2>
  <derivation evince-48.6>
]
```

**Declared in:** [home-manager/modules/misc/xdg/mime-apps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime-apps.nix)

## `xdg.mimeApps.defaultApplications`

The default application to be used for a given mimetype. This is, for instance, the one that will be started when double-clicking on a file in a file manager. If the application is no longer installed, the next application in the list is attempted, and so on.

Keys ending in `*` are treated as prefix globs. They are expanded against all MIME types known to the shared-mime-info database before being written to `mimeapps.list`. Exact keys take precedence over glob matches, e.g., `"text/html"` overrides `"text/*"`.

**Type:** `attribute set of ((list of string) or ((list of string) or string) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mimetype1 = [
    "default1.desktop"
    "default2.desktop"
  ];
  "text/*" = "default3.desktop";
  "text/html" = "default4.desktop";
}
```

**Declared in:** [home-manager/modules/misc/xdg/mime-apps.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/mime-apps.nix)

## `xdg.portal.enable`

Whether to enable [XDG desktop integration](https://github.com/flatpak/xdg-desktop-portal).

Note, if you installed Home Manager via its NixOS module and 'home-manager.useUserPackages' is enabled, make sure to add

```nix
environment.pathsToLink = [ "/share/xdg-desktop-portal" "/share/applications" ];
```

to your NixOS configuration so that the portal definitions and DE provided configurations get linked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg/portal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/portal.nix)

## `xdg.portal.config`

Sets which portal backend should be used to provide the implementation for the requested interface. For details check `portals.conf(5)`.

These will be written with the name `$desktop-portals.conf` for `xdg.portal.config.$desktop` and `portals.conf` for `xdg.portal.config.common` as an exception.

These, together with `xdg.portal.configPackages`, will be joined into a directory and passed to `xdg-desktop-portal.service` through a `NIXOS_XDG_DESKTOP_PORTAL_CONFIG_DIR` variable.

**Type:** `attribute set of attribute set of (string or ((list of string) or string) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  common = {
    default = [
      "gtk"
    ];
  };
  pantheon = {
    default = [
      "pantheon"
      "gtk"
    ];
    "org.freedesktop.impl.portal.Secret" = [
      "gnome-keyring"
    ];
  };
  x-cinnamon = {
    default = [
      "xapp"
      "gtk"
    ];
  };
}
```

**Declared in:** [home-manager/modules/misc/xdg/portal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/portal.nix)

## `xdg.portal.configPackages`

List of packages that provide XDG desktop portal configuration, usually in the form of `share/xdg-desktop-portal/$desktop-portals.conf`.

Note that configs in `xdg.portal.config` will be preferred if set.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.gnome-session ]
```

**Declared in:** [home-manager/modules/misc/xdg/portal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/portal.nix)

## `xdg.portal.extraPortals`

List of additional portals that should be added to the environment.

The directory where the portal definitions have been merged together (likely `~/.nix-profile/share/xdg-desktop-portal/portals`) will get passed to `xdg-desktop-portal.service` via the `NIX_XDG_DESKTOP_PORTAL_DIR` environment variable.

Portals allow interaction with system, like choosing files or taking screenshots. At minimum, a desktop portal implementation should be listed.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/misc/xdg/portal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/portal.nix)

## `xdg.portal.xdgOpenUsePortal`

Sets environment variable `NIXOS_XDG_OPEN_USE_PORTAL` to `1` This will make `xdg-open` use the portal to open programs, which resolves bugs involving programs opening inside FHS envs or with unexpected env vars set from wrappers. See [#160923](https://github.com/NixOS/nixpkgs/issues/160923) for more info.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg/portal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/portal.nix)

## `xdg.stateFile`

Attribute set of files to link into the user's XDG state home.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.enable`

Whether this file should be generated. This option allows specific files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.executable`

Set the execute bit. If `null`, defaults to the mode of the `source` file or to `false` for files created through the `text` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.force`

Whether the target path should be unconditionally replaced by the managed file source. Warning, this will silently delete the target regardless of whether it is a file or link.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.ignorelinks`

When `recursive` is enabled, adds the `-ignorelinks` flag to lndir.

It causes lndir to not treat symbolic links in the source directory specially. The link created in the target directory will point back to the corresponding symbolic link in the source directory. If that link points to a directory, the resulting target will be a link to the source tree's symlink rather than a recursively linked directory tree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.onChange`

Shell commands to run when file has changed between generations. The script will be run *after* the new files have been linked into place.

Note, this code is always run when `recursive` is enabled.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.recursive`

If the file source is a directory, then this option determines whether the directory should be recursively linked to the target location. This option has no effect if the source is a file.

If `false` (the default) then the target will be a symbolic link to the source directory. If `true` then the target will be a directory structure matching the source's but whose leaves are symbolic links to the files of the source directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.source`

Path of the source file or directory. If [`xdg.stateFile.<name>.text`](#xdgstatefilenametext) is non-null then this option will automatically point to a file containing that text.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.target`

Path to target file relative to \<varname>xdg.stateHome\</varname>.

**Type:** `non-empty string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateFile.<name>.text`

Text of the file. If this option is null then [`xdg.stateFile.<name>.source`](#xdgstatefilenamesource) must be set.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.stateHome`

Absolute path to directory holding application states.

Sets `XDG_STATE_HOME` for the user if `xdg.enable` is set `true`.

**Type:** `absolute path`

**Default:**

```nix
"~/.local/state"
```

**Declared in:** [home-manager/modules/misc/xdg](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg)

## `xdg.systemDirs.config`

Directory names to add to `XDG_CONFIG_DIRS` in the user session.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/etc/xdg"
]
```

**Declared in:** [home-manager/modules/misc/xdg/system-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/system-dirs.nix)

## `xdg.systemDirs.data`

Directory names to add to `XDG_DATA_DIRS` in the user session.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/usr/share"
  "/usr/local/share"
]
```

**Declared in:** [home-manager/modules/misc/xdg/system-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/system-dirs.nix)

## `xdg.terminal-exec.enable`

Whether to enable xdg-terminal-exec, the [proposed](https://gitlab.freedesktop.org/xdg/xdg-specs/-/merge_requests/46) Default Terminal Execution Specification.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg/terminal-exec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/terminal-exec.nix)

## `xdg.terminal-exec.package`

The xdg-terminal-exec package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.xdg-terminal-exec
```

**Declared in:** [home-manager/modules/misc/xdg/terminal-exec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/terminal-exec.nix)

## `xdg.terminal-exec.settings`

Configuration options for the Default Terminal Execution Specification.

The keys are the desktop environments that are matched (case-insensitively) against `XDG_CURRENT_DESKTOP`, or `default` which is used when the current desktop environment is not found in the configuration. The values are a list of terminals' [desktop file IDs](https://specifications.freedesktop.org/desktop-entry-spec/latest/ar01s02.html#desktop-file-id) to try in order of decreasing priority.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GNOME = [
    "com.raggesilver.BlackBox.desktop"
    "org.gnome.Terminal.desktop"
  ];
  default = [
    "kitty.desktop"
  ];
}
```

**Declared in:** [home-manager/modules/misc/xdg/terminal-exec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/terminal-exec.nix)

## `xdg.userDirs.enable`

Whether to manage `$XDG_CONFIG_HOME/user-dirs.dirs`.

The generated file is read-only.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.package`

The xdg-user-dirs package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.xdg-user-dirs
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.createDirectories`

Whether to enable automatic creation of the XDG user directories.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.desktop`

The Desktop directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Desktop"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.documents`

The Documents directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Documents"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.download`

The Downloads directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Downloads"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.extraConfig`

Other user directories.

The key ‘MISC’ corresponds to the user-dirs entry ‘XDG_MISC_DIR’.

**Type:** `attribute set of (string or absolute path convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MISC = "${config.home.homeDirectory}/Misc";
}
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.music`

The Music directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Music"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.pictures`

The Pictures directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Pictures"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.projects`

The Projects directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Projects"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.publicShare`

The Public share directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Public"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.setSessionVariables`

Whether to set the XDG user dir environment variables, like `XDG_DESKTOP_DIR`.

> **Note:** The recommended way to get these values is via the `xdg-user-dir` command or by processing `$XDG_CONFIG_HOME/user-dirs.dirs` directly in your application.

This defaults to `true` for state version \< 26.05 and `false` otherwise.

**Type:** `boolean`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "26.05" then false else true
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.templates`

The Templates directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Templates"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)

## `xdg.userDirs.videos`

The Videos directory.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
"${config.home.homeDirectory}/Videos"
```

**Declared in:** [home-manager/modules/misc/xdg/user-dirs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xdg/user-dirs.nix)
