---
title: "programs.windsurf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/windsurf.html"
license: "MIT"
options: 20
---

# programs.windsurf

## `programs.windsurf.enable`

Whether to enable Windsurf.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.package`

The windsurf package to use. Version of Windsurf to install.

**Type:** `null or package`

**Default:**

```nix
pkgs.windsurf
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.argvSettings`

Configuration written to Windsurf's `argv.json`. This can be a JSON object or a path to a custom JSON file.

**Type:** `absolute path or JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  enable-crash-reporter = false;
}
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.mutableExtensionsDir`

Whether extensions can be installed or updated manually or by Windsurf. Mutually exclusive to programs.windsurf.profiles.

**Type:** `boolean`

**Default:**

```nix
(removeAttrs config.programs.windsurf.profiles [ "default" ]) == { }
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles`

A list of all Windsurf profiles. Mutually exclusive to programs.windsurf.mutableExtensionsDir

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.enableExtensionUpdateCheck`

Whether to enable update notifications for extensions. Can only be set for the default profile, but it applies to all profiles.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into [`programs.windsurf.profiles.<name>.userMcp`](#programswindsurfprofilesnameusermcp).

Note: Settings defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with [`programs.windsurf.profiles.<name>.userMcp`](#programswindsurfprofilesnameusermcp), with Windsurf settings taking precedence.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.enableUpdateCheck`

Whether to enable update checks/notifications. Can only be set for the default profile, but it applies to all profiles.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.extensions`

The extensions Windsurf should be started with.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.vscode-extensions.bbenoist.nix ]
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.globalSnippets`

Defines global user snippets.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  fixme = {
    body = [
      "$LINE_COMMENT FIXME: $0"
    ];
    description = "Insert a FIXME remark";
    prefix = [
      "fixme"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.keybindings`

Keybindings written to Windsurf's `keybindings.json`. This can be a JSON object or a path to a custom JSON file.

**Type:** `absolute path or list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    command = "editor.action.clipboardCopyAction";
    key = "ctrl+c";
    when = "textInputFocus";
  }
]
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.keybindings.*.args`

Optional arguments for a command.

**Type:** `null or JSON value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  direction = "up";
}
```

## `programs.windsurf.profiles.<name>.keybindings.*.command`

The VS Code command to execute.

**Type:** `string`

**Example:**

```nix
"editor.action.clipboardCopyAction"
```

## `programs.windsurf.profiles.<name>.keybindings.*.key`

The key or key-combination to bind.

**Type:** `string`

**Example:**

```nix
"ctrl+c"
```

## `programs.windsurf.profiles.<name>.keybindings.*.when`

Optional context filter.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"textInputFocus"
```

## `programs.windsurf.profiles.<name>.languageSnippets`

Defines user snippets for different languages.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  haskell = {
    fixme = {
      body = [
        "$LINE_COMMENT FIXME: $0"
      ];
      description = "Insert a FIXME remark";
      prefix = [
        "fixme"
      ];
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.mutableUserSettings`

Whether to enable mutable user settings for Windsurf.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.userMcp`

Configuration written to Windsurf's `mcp.json`. This can be a JSON object or a path to a custom JSON file.

**Type:** `absolute path or JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  servers = {
    Github = {
      url = "https://api.githubcopilot.com/mcp/";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.userSettings`

Configuration written to Windsurf's `settings.json`. This can be a JSON object or a path to a custom JSON file.

**Type:** `absolute path or JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "[nix]" = {
    "editor.tabSize" = 2;
  };
  "files.autoSave" = "off";
}
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)

## `programs.windsurf.profiles.<name>.userTasks`

Configuration written to Windsurf's `tasks.json`. This can be a JSON object or a path to a custom JSON file.

**Type:** `absolute path or JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  tasks = [
    {
      command = "hello";
      label = "Hello task";
      type = "shell";
    }
  ];
  version = "2.0.0";
}
```

**Declared in:** [home-manager/modules/programs/windsurf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/windsurf.nix)
