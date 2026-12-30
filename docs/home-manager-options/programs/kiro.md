---
title: "programs.kiro"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kiro.html"
license: "MIT"
options: 20
---

# programs.kiro

## `programs.kiro.enable`

Whether to enable Kiro.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.package`

The kiro package to use. Version of Kiro to install.

**Type:** `null or package`

**Default:**

```nix
pkgs.kiro
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.argvSettings`

Configuration written to Kiro's `argv.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.mutableExtensionsDir`

Whether extensions can be installed or updated manually or by Kiro. Mutually exclusive to programs.kiro.profiles.

**Type:** `boolean`

**Default:**

```nix
(removeAttrs config.programs.kiro.profiles [ "default" ]) == { }
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles`

A list of all Kiro profiles. Mutually exclusive to programs.kiro.mutableExtensionsDir

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.enableExtensionUpdateCheck`

Whether to enable update notifications for extensions. Can only be set for the default profile, but it applies to all profiles.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into [`programs.kiro.profiles.<name>.userMcp`](#programskiroprofilesnameusermcp).

Note: Settings defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with [`programs.kiro.profiles.<name>.userMcp`](#programskiroprofilesnameusermcp), with Kiro settings taking precedence.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.enableUpdateCheck`

Whether to enable update checks/notifications. Can only be set for the default profile, but it applies to all profiles.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.extensions`

The extensions Kiro should be started with.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.vscode-extensions.bbenoist.nix ]
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.globalSnippets`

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.keybindings`

Keybindings written to Kiro's `keybindings.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.keybindings.*.args`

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

## `programs.kiro.profiles.<name>.keybindings.*.command`

The VS Code command to execute.

**Type:** `string`

**Example:**

```nix
"editor.action.clipboardCopyAction"
```

## `programs.kiro.profiles.<name>.keybindings.*.key`

The key or key-combination to bind.

**Type:** `string`

**Example:**

```nix
"ctrl+c"
```

## `programs.kiro.profiles.<name>.keybindings.*.when`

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

## `programs.kiro.profiles.<name>.languageSnippets`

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.mutableUserSettings`

Whether to enable mutable user settings for Kiro.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.userMcp`

Configuration written to Kiro's `mcp.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.userSettings`

Configuration written to Kiro's `settings.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)

## `programs.kiro.profiles.<name>.userTasks`

Configuration written to Kiro's `tasks.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/kiro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro.nix)
