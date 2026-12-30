---
title: "programs.vscode"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vscode.html"
license: "MIT"
options: 23
---

# programs.vscode

## `programs.vscode.enable`

Whether to enable Visual Studio Code.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.package`

The vscode package to use. Version of Visual Studio Code to install.

**Type:** `null or package`

**Default:**

```nix
pkgs.vscode
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.argvSettings`

Configuration written to Visual Studio Code's `argv.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.haskell.enable`

Whether to enable Haskell integration for Visual Studio Code.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vscode/haskell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode/haskell.nix)

## `programs.vscode.haskell.hie.enable`

Whether to enable Haskell IDE engine integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vscode/haskell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode/haskell.nix)

## `programs.vscode.haskell.hie.executablePath`

The path to the Haskell IDE Engine executable.

Because hie-nix is not packaged in Nixpkgs, you need to add it as an overlay or set this option. Example overlay configuration:

```nix
nixpkgs.overlays = [
  (self: super: { hie-nix = import ~/src/hie-nix {}; })
]
```

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.hie-nix.hies}/bin/hie-wrapper"
```

**Example:**

```nix
(import ~/src/haskell-ide-engine {}).hies + "/bin/hie-wrapper";
```

**Declared in:** [home-manager/modules/programs/vscode/haskell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode/haskell.nix)

## `programs.vscode.mutableExtensionsDir`

Whether extensions can be installed or updated manually or by Visual Studio Code. Mutually exclusive to programs.vscode.profiles.

**Type:** `boolean`

**Default:**

```nix
(removeAttrs config.programs.vscode.profiles [ "default" ]) == { }
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles`

A list of all Visual Studio Code profiles. Mutually exclusive to programs.vscode.mutableExtensionsDir

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.enableExtensionUpdateCheck`

Whether to enable update notifications for extensions. Can only be set for the default profile, but it applies to all profiles.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into [`programs.vscode.profiles.<name>.userMcp`](#programsvscodeprofilesnameusermcp).

Note: Settings defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with [`programs.vscode.profiles.<name>.userMcp`](#programsvscodeprofilesnameusermcp), with Visual Studio Code settings taking precedence.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.enableUpdateCheck`

Whether to enable update checks/notifications. Can only be set for the default profile, but it applies to all profiles.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.extensions`

The extensions Visual Studio Code should be started with.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.vscode-extensions.bbenoist.nix ]
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.globalSnippets`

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.keybindings`

Keybindings written to Visual Studio Code's `keybindings.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.keybindings.*.args`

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

## `programs.vscode.profiles.<name>.keybindings.*.command`

The VS Code command to execute.

**Type:** `string`

**Example:**

```nix
"editor.action.clipboardCopyAction"
```

## `programs.vscode.profiles.<name>.keybindings.*.key`

The key or key-combination to bind.

**Type:** `string`

**Example:**

```nix
"ctrl+c"
```

## `programs.vscode.profiles.<name>.keybindings.*.when`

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

## `programs.vscode.profiles.<name>.languageSnippets`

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.mutableUserSettings`

Whether to enable mutable user settings for Visual Studio Code.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.userMcp`

Configuration written to Visual Studio Code's `mcp.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.userSettings`

Configuration written to Visual Studio Code's `settings.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)

## `programs.vscode.profiles.<name>.userTasks`

Configuration written to Visual Studio Code's `tasks.json`. This can be a JSON object or a path to a custom JSON file.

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

**Declared in:** [home-manager/modules/programs/vscode](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vscode)
