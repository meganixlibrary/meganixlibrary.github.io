---
title: "programs.gram"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gram.html"
license: "MIT"
options: 10
---

# programs.gram

## `programs.gram.enable`

Whether to enable Gram.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.package`

The gram package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gram
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.debugger`

List of [debug tasks](https://gram-editor.com/docs/debugger/) to write to `debug.jsonc`.

**Type:** `(list of (JSON value)) or strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    adapter = "Example adapter name";
    cwd = "$GRAM_WORKTREE_ROOT";
    label = "Example Start debugger config";
    program = "path_to_program";
    request = "launch";
  }
]
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.extensionPackages`

List of extension packages to install.

See also:

- <https://codeberg.org/niklaskorz/nix-gram-extensions>
- <https://github.com/DuskSystems/nix-zed-extensions>

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with gram-extensions; [ catppuccin ]
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.extraPackages`

List of extra packages available to Gram.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ nil ]
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.keymaps`

List of [key bindings](https://gram-editor.com/docs/key-bindings/) to write to `keymap.jsonc`.

**Type:** `(list of (JSON value)) or strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    bindings = {
      ctrl-left = "editor::SelectSmallerSyntaxNode";
      ctrl-right = "editor::SelectLargerSyntaxNode";
    };
  }
  {
    bindings = {
      o = "project_panel::Open";
    };
    context = "ProjectPanel && not_editing";
  }
]
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.settings`

Set of [settings](https://gram-editor.com/docs/configuring-gram/) to write to `settings.jsonc`.

**Type:** `(attribute set of (JSON value)) or strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  buffer_font_family = "JetBrains Mono";
  buffer_font_size = 14;
  buffer_font_weight = 400;
}
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.snippets`

Set of [snippets](https://gram-editor.com/docs/snippets/) to write to `snippets/‹name›.json`.

**Type:** `attribute set of ((attribute set of (JSON value)) or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  html = {
    "Define doctype" = {
      body = [
        "<!DOCTYPE>"
        "$1"
      ];
      description = "Defines the document type";
      prefix = "doctype";
    };
  };
  javascript = {
    "Log to console" = {
      body = [
        "console.info(\"Hello, \${1:World}!\")"
        "$0"
      ];
      description = "Logs to console";
      prefix = "log";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.tasks`

List of [tasks](https://gram-editor.com/docs/tasks/) to write to `tasks.jsonc`.

**Type:** `(list of (JSON value)) or strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    allow_concurrent_runs = false;
    command = "for i in {1..5}; do echo \"Hello $i/5\"; sleep 1; done";
    env = {
      foo = "bar";
    };
    hide = "never";
    label = "Example task";
    reveal = "always";
    save = "none";
    shell = "system";
    show_command = true;
    show_summary = true;
    use_new_terminal = false;
  }
]
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)

## `programs.gram.themes`

Set of [local themes](https://gram-editor.com/docs/themes/) to write to `themes/‹name›.json`.

**Type:** `attribute set of ((attribute set of (JSON value)) or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my-cool-theme = {
    name = "My Cool Theme";
    author = "You!";
    themes = [
      {
        name = "My Cool Dark Theme";
        appearance = "dark";
        style = {
          "editor.background" = "#000";
          # ...
        };
      }
      {
        name = "My Cool Light Theme";
        appearance = "light";
        style = {
          "editor.background" = "#fff";
          # ...
        };
      }
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/gram.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gram.nix)
