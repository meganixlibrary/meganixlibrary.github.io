---
title: "programs.zed-editor"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/zed-editor.html"
license: "MIT"
options: 16
---

# programs.zed-editor

## `programs.zed-editor.enable`

Whether to enable Zed, the high performance, multiplayer code editor from the creators of Atom and Tree-sitter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.enableMcpIntegration`

Whether to integrate the MCP server config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into `programs.zed-editor.userSettings.context_servers`.

Note: Settings defined in `programs.zed-editor.userSettings.context_servers` will take precedence over the generated MCP configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.package`

The zed-editor package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.zed-editor
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.defaultEditor`

Whether to set `zeditor -w` as the default editor using the `EDITOR` and `VISUAL` environment variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.extensions`

A list of the extensions Zed should install on startup. Use the name of a repository in the [extension list](https://github.com/zed-industries/extensions/tree/main/extensions).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "swift"
  "nix"
  "xy-zed"
]
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.extraPackages`

Extra packages available to Zed.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.nixd ]
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.installRemoteServer`

Whether to symlink the Zed's remote server binary to the expected location. This allows remotely connecting to this system from a distant Zed client.

For more information, consult the ["Remote Server" section](https://wiki.nixos.org/wiki/Zed#Remote_Server) in the wiki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.mutableUserDebug`

Whether user debug configurations (debug.json) can be updated by zed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.mutableUserKeymaps`

Whether user keymaps (keymap.json) can be updated by zed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.mutableUserSettings`

Whether user settings (settings.json) can be updated by zed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.mutableUserTasks`

Whether user tasks (tasks.json) can be updated by zed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.themes`

Each theme is written to `$XDG_CONFIG_HOME/zed/themes/theme-name.json` where the name of each attribute is the theme-name

See <https://zed.dev/docs/extensions/themes> for the structure of a Zed theme

**Type:** `attribute set of (JSON value or absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.userDebug`

Configuration written to Zed's `debug.json`.

Global debug configurations for Zed's [Debugger](https://zed.dev/docs/debugger).

**Type:** `JSON value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    adapter = "Delve";
    label = "Go (Delve)";
    mode = "debug";
    program = "$ZED_FILE";
    request = "launch";
  }
]
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.userKeymaps`

Configuration written to Zed's `keymap.json`.

**Type:** `JSON value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    context = "Workspace";
    bindings = {
      ctrl-shift-t = "workspace::NewTerminal";
    };
  };
]
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.userSettings`

Configuration written to Zed's `settings.json`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  buffer_font_size = 16;
  features = {
    copilot = false;
  };
  telemetry = {
    metrics = false;
  };
  ui_font_size = 16;
  vim_mode = false;
}
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)

## `programs.zed-editor.userTasks`

Configuration written to Zed's `tasks.json`.

[List of tasks](https://zed.dev/docs/tasks) that can be run from the command palette.

**Type:** `JSON value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    args = [
      "fmt"
      "$ZED_WORKTREE_ROOT"
    ];
    command = "nix";
    label = "Format Code";
  }
]
```

**Declared in:** [home-manager/modules/programs/zed-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zed-editor.nix)
