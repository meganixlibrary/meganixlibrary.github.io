---
title: "home"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/home.html"
license: "MIT"
options: 70
---

# home

## `home.enableDebugInfo`

Some Nix packages provide debug symbols for `gdb` in the `debug` output. This option ensures that those are automatically fetched from the binary cache if available and `gdb` is configured to find those symbols.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/debug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/debug.nix)

## `home.enableNixpkgsReleaseCheck`

Determines whether to check for release version mismatch between Home Manager and Nixpkgs. Using mismatched versions is likely to cause errors and unexpected behavior. It is therefore highly recommended to use a release of Home Manager that corresponds with your chosen release of Nixpkgs.

When this option is enabled and a mismatch is detected then a warning will be printed when the user configuration is being built.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.packages`

The set of packages to appear in the user environment.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.activation`

The activation scripts blocks to run when activating a Home Manager generation. Any entry here should be idempotent, meaning running twice or more times produces the same result as running it once.

If the script block produces any observable side effect, such as writing or deleting files, then it *must* be placed after the special `writeBoundary` script block. Prior to the write boundary one can place script blocks that verifies, but does not modify, the state of the system and exits if an unexpected state is found. For example, the `checkLinkTargets` script block checks for collisions between non-managed files and files defined in [`home.file`](#homefile).

A script block should respect the `DRY_RUN` variable. If it is set then the actions taken by the script should be logged to standard out and not actually performed. A convenient shell function `run` is provided for activation script blocks. It is used as follows:

- `run {command}`

  Runs the given command on live run, otherwise prints the command to standard output.

- `run --quiet {command}`

  Runs the given command on live run and sends its standard output to `/dev/null`, otherwise prints the command to standard output.

- `run --silence {command}`

  Runs the given command on live run and sends its standard and error output to `/dev/null`, otherwise prints the command to standard output.

The `--quiet` and `--silence` flags are mutually exclusive.

A script block should also respect the `VERBOSE` variable, and if set print information on standard out that may be useful for debugging any issue that may arise. The variable `VERBOSE_ARG` is set to `--verbose` if verbose output is enabled. You can also use the provided shell function `verboseEcho`, which acts as `echo` when verbose output is enabled.

**Type:** `DAG of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myActivationAction = lib.hm.dag.entryAfter ["writeBoundary"] ''
    run ln -s $VERBOSE_ARG \
        ${builtins.toPath ./link-me-directly} $HOME
  '';
}
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.backupCommand`

On activation run this command on each existing file rather than exiting with an error.

This is useful for standalone installations, for example when using `home-manager.lib.homeManagerConfiguration`, where this cannot be set through the `home-manager` command line tool's `-B` option.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
${pkgs.trash-cli}/bin/trash
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.backupFileExtension`

On activation move existing files by appending the given file extension rather than exiting with an error.

This is useful for standalone installations, for example when using `home-manager.lib.homeManagerConfiguration`, where this cannot be set through the `home-manager` command line tool's `-b` option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"backup"
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.checks`

Packages that are added as dependencies of the home's build, usually for the purpose of validating some part of the configuration.

Unlike `home.extraDependencies`, these store paths do not become part of the built home configuration.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.extraDependencies`

A list of paths that should be included in the home closure but generally not visible.

For build-time checks the `home.checks` option is more appropriate for that purpose as checks should not leave a trace in the built home configuration.

**Type:** `list of path in the Nix store`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.extraOutputsToInstall`

List of additional package outputs of the packages `home.packages` that should be installed into the user environment.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "doc"
  "info"
  "devdoc"
]
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.file`

Attribute set of files to link into the user home.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.enable`

Whether this file should be generated. This option allows specific files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.executable`

Set the execute bit. If `null`, defaults to the mode of the `source` file or to `false` for files created through the `text` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.force`

Whether the target path should be unconditionally replaced by the managed file source. Warning, this will silently delete the target regardless of whether it is a file or link.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.ignorelinks`

When `recursive` is enabled, adds the `-ignorelinks` flag to lndir.

It causes lndir to not treat symbolic links in the source directory specially. The link created in the target directory will point back to the corresponding symbolic link in the source directory. If that link points to a directory, the resulting target will be a link to the source tree's symlink rather than a recursively linked directory tree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.onChange`

Shell commands to run when file has changed between generations. The script will be run *after* the new files have been linked into place.

Note, this code is always run when `recursive` is enabled.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.recursive`

If the file source is a directory, then this option determines whether the directory should be recursively linked to the target location. This option has no effect if the source is a file.

If `false` (the default) then the target will be a symbolic link to the source directory. If `true` then the target will be a directory structure matching the source's but whose leaves are symbolic links to the files of the source directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.source`

Path of the source file or directory. If [`home.file.<name>.text`](#homefilenametext) is non-null then this option will automatically point to a file containing that text.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.target`

Path to target file relative to `HOME`.

**Type:** `non-empty string`

**Default:**

```nix
name
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.file.<name>.text`

Text of the file. If this option is null then [`home.file.<name>.source`](#homefilenamesource) must be set.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/files.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/files.nix)

## `home.homeDirectory`

The user's home directory. Must be an absolute path.

If Home Manager is installed as a NixOS or nix-darwin submodule, it is set to `osConfig.users.users.<name>.home`.

**Type:** `absolute path`

**Default:**

`$HOME`, for state version \< 20.09\
undefined, otherwise.

**Example:**

```nix
"/home/jane.doe"
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.keyboard`

Keyboard configuration. Set to `null` to disable Home Manager keyboard management.

**Type:** `null or (submodule)`

**Default:**

```nix
"{ }"  for state version < 21.11,
"null" for state version ≥ 21.11
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.keyboard.layout`

Keyboard layout. If `null`, then the system configuration will be used.

This defaults to `null` for state version ≥ 19.09 and `"us"` otherwise.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.keyboard.model`

Keyboard model.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"presario"
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.keyboard.options`

X keyboard options; layout switching goes here.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "grp:caps_toggle"
  "grp_led:scroll"
]
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.keyboard.variant`

X keyboard variant. If `null`, then the system configuration will be used.

This defaults to `null` for state version ≥ 19.09 and `""` otherwise.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"colemak"
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language`

Language configuration.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.address`

The language to use for addresses.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.base`

The language to use unless overridden by a more specific option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.collate`

The language to use for collation (alphabetical ordering).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.ctype`

Character classification category.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.measurement`

The language to use for measurement values.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.messages`

The language to use for messages, application UI languages, etc.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.monetary`

The language to use for formatting currencies and money amounts.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.name`

The language to use for personal names.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.numeric`

The language to use for numerical values.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.paper`

The language to use for paper sizes.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.telephone`

The language to use for telephone numbers.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.language.time`

The language to use for formatting times.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.overwriteBackup`

Whether to force overwriting of existing backup files when using [`home.backupFileExtension`](#homebackupfileextension).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.pointerCursor`

Cursor configuration.

Top-level options declared under this submodule are backend independent options. Options declared under namespaces such as `x11` are backend specific options. By default, only backend independent cursor configurations are generated. If you need configurations for specific backends, you can toggle them via the enable option. For example, [`home.pointerCursor.x11.enable`](#homepointercursorx11enable) will enable x11 cursor configurations.

Note that this will merely generate the cursor configurations. To apply the configurations, the relevant subsystems must also be configured. For example, [`home.pointerCursor.gtk.enable`](#homepointercursorgtkenable) will generate the gtk cursor configuration, but [`gtk.enable`](gtk.md#gtkenable) needs to be set for it to be applied.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.enable`

Whether to enable cursor config generation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.package`

Package providing the cursor theme.

**Type:** `package`

**Example:**

```nix
pkgs.vanilla-dmz
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.dotIcons.enable`

Whether to enable `.icons` config generation for [`home.pointerCursor`](#homepointercursor) .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.gtk.enable`

Whether to enable gtk config generation for [`home.pointerCursor`](#homepointercursor) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.gtk.size`

The cursor size for gtk.

**Type:** `signed integer`

**Default:**

```nix
"config.home.pointerCursor.size"
```

**Example:**

```nix
32
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.hyprcursor.enable`

Whether to enable hyprcursor config generation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.hyprcursor.size`

The cursor size for hyprcursor.

**Type:** `signed integer`

**Default:**

```nix
"config.home.pointerCursor.size"
```

**Example:**

```nix
32
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.name`

The cursor name within the package.

**Type:** `string`

**Example:**

```nix
"Vanilla-DMZ"
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.size`

The cursor size.

**Type:** `signed integer`

**Default:**

```nix
32
```

**Example:**

```nix
64
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.sway.enable`

Whether to enable sway config generation for [`home.pointerCursor`](#homepointercursor).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.sway.size`

The cursor size for sway.

**Type:** `signed integer`

**Default:**

```nix
"config.home.pointerCursor.size"
```

**Example:**

```nix
32
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.x11.enable`

Whether to enable x11 config generation for [`home.pointerCursor`](#homepointercursor) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.x11.defaultCursor`

The default cursor file to use within the package.

**Type:** `string`

**Default:**

```nix
"left_ptr"
```

**Example:**

```nix
"X_cursor"
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.pointerCursor.x11.size`

The cursor size for x11.

**Type:** `signed integer`

**Default:**

```nix
"config.home.pointerCursor.size"
```

**Example:**

```nix
32
```

**Declared in:** [home-manager/modules/config/home-cursor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/config/home-cursor.nix)

## `home.preferXdgDirectories`

Whether to make programs use XDG directories whenever supported.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.profileDirectory`

The profile directory where Home Manager generations are installed.

**Type:** `absolute path` (read only)

**Default:**

- `/etc/profiles/per-user/${home.username}`, if Home Manager is installed as\
  a submodule and `home-manager.useUserPackages` is enabled, else
- `${xdg.stateHome}/nix/profile`, if `nix.useXdg` is enabled, else
- `${home.homeDirectory}/.nix-profile`.

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.services`

Home Manager [modular services](https://nixos.org/manual/nixos/unstable/#modular-services).

Each entry is an abstract service that may declare a `process.argv` and Home Manager-style `systemd.user.{services,sockets}` units (INI section shape). Units are emitted under Home Manager's [`systemd.user.services`](systemd.md#systemduserservices) (and friends) with the service name as a prefix. Mirrors `system.services` in NixOS.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services-modular](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services-modular)

## `home.sessionPath`

Extra directories to prepend to `PATH`.

These directories are added to the `PATH` variable in a double-quoted context, so expressions like `$HOME` are expanded by the shell. However, since expressions like `~` or `*` are escaped, they will end up in the `PATH` verbatim.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "$HOME/.local/bin"
  "\${xdg.configHome}/emacs/bin"
  ".git/safe/../../bin"
]
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.sessionSearchVariables`

Extra directories to prepend to arbitrary PATH-like environment variables (e.g.: `MANPATH`). The values will be concatenated by `:`. These directories are added to the environment variable in a double-quoted context, so expressions like `$HOME` are expanded by the shell. However, since expressions like `~` or `*` are escaped, they will end up in the environment verbatim.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MANPATH = [
    "$HOME/.npm-packages/man"
    "\${xdg.configHome}/.local/share/man"
  ];
}
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.sessionVariables`

Environment variables to always set at login.

The values may refer to other environment variables using POSIX.2 style variable references. For example, a variable `parameter` may be referenced as `$parameter` or `${parameter}`. A default value `foo` may be given as per `${parameter:-foo}` and, similarly, an alternate value `bar` can be given as per `${parameter:+bar}`.

Note, these variables may be set in any order so no session variable may have a runtime dependency on another session variable. In particular code like

```nix
home.sessionVariables = {
  FOO = "Hello";
  BAR = "$FOO World!";
};
```

may not work as expected. If you need to reference another session variable (even if it is declared by using other options like [`xdg.configHome`](xdg.md#xdgconfighome)), then do so inside Nix instead. The above example then becomes

```nix
home.sessionVariables = {
  FOO = "Hello";
  BAR = "${config.home.sessionVariables.FOO} World!";
};
```

Setting a value to `null` will skip setting the variable at all, which may be useful when overriding.

**Type:** `lazy attribute set of (null or string or absolute path or signed integer or floating point number or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EDITOR = "emacs";
  GS_OPTIONS = "-sPAPERSIZE=a4";
}
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.shell.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableShellIntegration`](#homeshellenableshellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/shell.nix)

## `home.shell.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableShellIntegration`](#homeshellenableshellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/shell.nix)

## `home.shell.enableIonIntegration`

Whether to enable Ion integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableShellIntegration`](#homeshellenableshellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/shell.nix)

## `home.shell.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableShellIntegration`](#homeshellenableshellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/shell.nix)

## `home.shell.enableShellIntegration`

Whether to globally enable shell integration for all supported shells.

Individual shell integrations can be overridden with their respective `shell.enable<SHELL>Integration` option. For example, the following declaration globally disables shell integration for Bash:

```nix
home.shell.enableBashIntegration = false;
```

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/shell.nix)

## `home.shell.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableShellIntegration`](#homeshellenableshellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/shell.nix)

## `home.shellAliases`

An attribute set that maps aliases (the top level attribute names in this option) to command strings or directly to build outputs.

This option should only be used to manage simple aliases that are compatible across all shells. If you need to use a shell specific feature then make sure to use a shell specific option, for example [`programs.bash.shellAliases`](programs/bash.md#programsbashshellaliases) for Bash.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  g = "git";
  "..." = "cd ../..";
}
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.stateVersion`

It is occasionally necessary for Home Manager to change configuration defaults in a way that is incompatible with stateful data. This could, for example, include switching the default data format or location of a file.

The *state version* indicates which default settings are in effect and will therefore help avoid breaking program configurations. Switching to a higher state version typically requires performing some manual steps, such as data conversion or moving files.

**Type:** `one of "18.09", "19.03", "19.09", "20.03", "20.09", "21.03", "21.05", "21.11", "22.05", "22.11", "23.05", "23.11", "24.05", "24.11", "25.05", "25.11", "26.05", "26.11"`

**Declared in:** [home-manager/modules/misc/version.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/version.nix)

## `home.uid`

The user's uid.

If Home Manager is installed as a NixOS or nix-darwin submodule, it is set to `osConfig.users.users.<name>.uid`.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
1000
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)

## `home.username`

The user's username.

If Home Manager is installed as a NixOS or nix-darwin submodule, it is set to `osConfig.users.users.<name>.name`.

**Type:** `non-empty string`

**Default:**

`$USER`, for state version \< 20.09,\
undefined, otherwise.

**Example:**

```nix
"jane.doe"
```

**Declared in:** [home-manager/modules/home-environment.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/home-environment.nix)
