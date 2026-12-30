---
title: "programs.smug"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/smug.html"
license: "MIT"
options: 19
---

# programs.smug

## `programs.smug.enable`

Whether to enable Smug session manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.package`

The smug package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.smug
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects`

Attribute set with project configurations.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.beforeStart`

Commands to execute before the tmux-session starts.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.env`

Environment Variables to set in session.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.root`

Root path in filesystem of the smug project. This is where tmux changes its directory to.

Application defaults to `$HOME`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.session`

Session name for the smug project.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
{ session = "project-\${worktree}"; }
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.stop`

Commands to execute after the tmux-session is destroyed.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows`

Windows to create in the project session

**Type:** `list of (submodule)`

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.commands`

Commands to execute when window starts.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.layout`

Layout of window when opening panes.

**Type:** `one of "main-horizontal", "main-vertical", "even-vertical", "even-horizontal", "tiled"`

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.manual`

Start window only manually, using the -w arg

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.name`

Name of the tmux window;

**Type:** `string`

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.panes`

Panes to open in a window.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.panes.*.commands`

Commands to execute when pane starts.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.panes.*.root`

Root path of pane. This is relative to the path of the smug project.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.panes.*.type`

Type of pane.

**Type:** `one of "horizontal", "vertical"`

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.root`

Root path of window. This is relative to the path of the smug project.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)

## `programs.smug.projects.<name>.windows.*.selected`

Whether this window should be selected by default at session start.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/smug.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/smug.nix)
