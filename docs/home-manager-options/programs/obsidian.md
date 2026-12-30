---
title: "programs.obsidian"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/obsidian.html"
license: "MIT"
options: 56
---

# programs.obsidian

## `programs.obsidian.enable`

Whether to enable obsidian.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.package`

The obsidian package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.obsidian
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.cli.enable`

Whether to enable the Obsidian CLI in `obsidian.json`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.app`

Settings to write to `app.json`.

Vault-specific settings take priority and will override these, if set.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.appearance`

Settings to write to `appearance.json`.

Vault-specific settings take priority and will override these, if set.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.communityPlugins`

Community plugins to install and activate.

Vault-specific settings take priority and will override these, if set.

**Type:** `null or (list of ((submodule) or package convertible to it))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.communityPlugins.*.enable`

Whether to enable the plugin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.communityPlugins.*.pkg`

The plugin package.

**Type:** `package`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.communityPlugins.*.settings`

Settings to include in the plugin's `data.json`.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.corePlugins`

Core plugins to activate.

Vault-specific settings take priority and will override these, if set.

**Type:** `null or (list of ((submodule) or (one of "audio-recorder", "backlink", "bases", "bookmarks", "canvas", "command-palette", "daily-notes", "editor-status", "file-explorer", "file-recovery", "footnotes", "global-search", "graph", "markdown-importer", "note-composer", "outgoing-link", "outline", "page-preview", "properties", "publish", "random-note", "slash-command", "slides", "switcher", "sync", "tag-pane", "templates", "webviewer", "word-count", "workspaces", "zk-prefixer") convertible to it))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.corePlugins.*.enable`

Whether to enable the plugin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.corePlugins.*.name`

The plugin.

**Type:** `one of "audio-recorder", "backlink", "bases", "bookmarks", "canvas", "command-palette", "daily-notes", "editor-status", "file-explorer", "file-recovery", "footnotes", "global-search", "graph", "markdown-importer", "note-composer", "outgoing-link", "outline", "page-preview", "properties", "publish", "random-note", "slash-command", "slides", "switcher", "sync", "tag-pane", "templates", "webviewer", "word-count", "workspaces", "zk-prefixer"`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.corePlugins.*.settings`

Plugin settings to include.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.cssSnippets`

CSS snippets to install.

Vault-specific settings take priority and will override these, if set.

**Type:** `null or (list of ((submodule) or absolute path convertible to it))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.cssSnippets.*.enable`

Whether to enable the snippet.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.cssSnippets.*.name`

Name of the snippet.

**Type:** `string`

**Default:**

```nix
lib.strings.removeSuffix ".css" (builtins.baseNameOf source)
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.cssSnippets.*.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.cssSnippets.*.text`

Text of the file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.extraFiles`

Extra files to link to the vault directory.

Vault-specific settings take priority and will override these, if set.

**Type:** `null or (attribute set of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.extraFiles.<name>.source`

Path of the source file or directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.extraFiles.<name>.target`

Path to target relative to the vault's directory.

**Type:** `string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.extraFiles.<name>.text`

Text of the file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.hotkeys`

Hotkeys to configure.

Vault-specific settings take priority and will override these, if set.

**Type:** `null or (attribute set of list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.hotkeys.<name>.*.key`

The hotkey.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.hotkeys.<name>.*.modifiers`

The hotkey modifiers.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.themes`

Themes to install.

Vault-specific settings take priority and will override these, if set.

**Type:** `null or (list of ((submodule) or package convertible to it))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.themes.*.enable`

Whether to set the theme as active.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.defaultSettings.themes.*.pkg`

The theme package.

**Type:** `package`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults`

List of vaults to create.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.enable`

Whether this vault should be generated.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.app`

Settings to write to app.json.

**Type:** `JSON value`

**Default:**

```nix
config.programs.obsidian.defaultSettings.app
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.appearance`

Settings to write to appearance.json.

**Type:** `JSON value`

**Default:**

```nix
config.programs.obsidian.defaultSettings.appearance
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.communityPlugins`

Community plugins to install and activate.

**Type:** `null or (list of ((submodule) or package convertible to it))`

**Default:**

```nix
config.programs.obsidian.defaultSettings.communityPlugins
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.communityPlugins.*.enable`

Whether to enable the plugin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.communityPlugins.*.pkg`

The plugin package.

**Type:** `package`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.communityPlugins.*.settings`

Settings to include in the plugin's `data.json`.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.corePlugins`

Core plugins to activate.

**Type:** `null or (list of ((submodule) or (one of "audio-recorder", "backlink", "bases", "bookmarks", "canvas", "command-palette", "daily-notes", "editor-status", "file-explorer", "file-recovery", "footnotes", "global-search", "graph", "markdown-importer", "note-composer", "outgoing-link", "outline", "page-preview", "properties", "publish", "random-note", "slash-command", "slides", "switcher", "sync", "tag-pane", "templates", "webviewer", "word-count", "workspaces", "zk-prefixer") convertible to it))`

**Default:**

```nix
config.programs.obsidian.defaultSettings.corePlugins
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.corePlugins.*.enable`

Whether to enable the plugin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.corePlugins.*.name`

The plugin.

**Type:** `one of "audio-recorder", "backlink", "bases", "bookmarks", "canvas", "command-palette", "daily-notes", "editor-status", "file-explorer", "file-recovery", "footnotes", "global-search", "graph", "markdown-importer", "note-composer", "outgoing-link", "outline", "page-preview", "properties", "publish", "random-note", "slash-command", "slides", "switcher", "sync", "tag-pane", "templates", "webviewer", "word-count", "workspaces", "zk-prefixer"`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.corePlugins.*.settings`

Plugin settings to include.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.cssSnippets`

CSS snippets to install.

**Type:** `null or (list of ((submodule) or absolute path convertible to it))`

**Default:**

```nix
config.programs.obsidian.defaultSettings.cssSnippets
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.cssSnippets.*.enable`

Whether to enable the snippet.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.cssSnippets.*.name`

Name of the snippet.

**Type:** `string`

**Default:**

```nix
lib.strings.removeSuffix ".css" (builtins.baseNameOf source)
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.cssSnippets.*.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.cssSnippets.*.text`

Text of the file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.extraFiles`

Extra files to link to the vault directory.

**Type:** `null or (attribute set of (submodule))`

**Default:**

```nix
config.programs.obsidian.defaultSettings.extraFiles
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.extraFiles.<name>.source`

Path of the source file or directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.extraFiles.<name>.target`

Path to target relative to the vault's directory.

**Type:** `string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.extraFiles.<name>.text`

Text of the file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.hotkeys`

Hotkeys to configure.

**Type:** `null or (attribute set of list of (submodule))`

**Default:**

```nix
config.programs.obsidian.defaultSettings.hotkeys
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.hotkeys.<name>.*.key`

The hotkey.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.hotkeys.<name>.*.modifiers`

The hotkey modifiers.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.themes`

Themes to install.

**Type:** `null or (list of ((submodule) or package convertible to it))`

**Default:**

```nix
config.programs.obsidian.defaultSettings.themes
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.themes.*.enable`

Whether to set the theme as active.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.settings.themes.*.pkg`

The theme package.

**Type:** `package`

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)

## `programs.obsidian.vaults.<name>.target`

Path to target vault relative to the user's `HOME`.

**Type:** `string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/programs/obsidian.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obsidian.nix)
