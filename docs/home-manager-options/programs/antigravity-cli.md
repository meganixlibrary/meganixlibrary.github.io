---
title: "programs.antigravity-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/antigravity-cli.html"
license: "MIT"
options: 18
---

# programs.antigravity-cli

## `programs.antigravity-cli.enable`

Whether to enable Antigravity CLI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into [`programs.antigravity-cli.mcpServers`](#programsantigravity-climcpservers).

Note: Any servers already present in [`programs.antigravity-cli.mcpServers`](#programsantigravity-climcpservers) is not overridden by servers present under the same name in [`programs.mcp.servers`](mcp.md#programsmcpservers)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.package`

The antigravity-cli package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.antigravity-cli
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.commands`

An attribute set of Gemini CLI custom commands to migrate to Antigravity CLI global skills.

The name of the attribute set will be the name of each generated skill directory.

**Type:** `attribute set of (open submodule of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
changelog = {
  prompt =
    ''
    Your task is to parse the `<version>`, `<change_type>`, and `<message>` from their input and use the `write_file` tool to correctly update the `CHANGELOG.md` file.
    '';
  description = "Adds a new entry to the project's CHANGELOG.md file.";
};
"git/fix" = { # Becomes /git:fix
  prompt = "Please analyze the staged git changes and provide a code fix for the issue described here: {{args}}.";
  description = "Generates a fix for a given GitHub issue.";
};
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.commands.<name>.description`

A brief, one-line description of what the command does. This text will be displayed next to your command in the /help menu. If you omit this field, a generic description will be generated from the filename.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.commands.<name>.prompt`

The prompt that will be sent to the Gemini model when the command is executed. This can be a single-line or multi-line string. The special placeholder {{args}} will be replaced with the text the user typed after the command name.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.context`

Global context(s) for Antigravity CLI.

The attribute name becomes the filename, with a `.md` extension added automatically. Each value is either:

- Inline content as a string
- A path to a file containing the content

The configured files are written to `~/.gemini/`.

Note: You can customize which context file names Antigravity CLI looks for by setting `settings.context.fileName`. For example:

```nix
settings = {
  context.fileName = ["AGENTS.md", "CONTEXT.md", "GEMINI.md"];
};
```

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GEMINI = ''
    # Global Context

    You are a helpful AI assistant for software development.

    ## Coding Standards

    - Follow consistent code style
    - Write clear comments
    - Test your changes
  '';

  AGENTS = ./path/to/agents.md;

  CONTEXT = ''
    Additional context instructions here.
  '';
}
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.defaultModel`

The default model to use for the CLI. Will be set as \$GEMINI_MODEL when configured.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"gemini-2.5-flash"
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.mcpServers`

MCP server configuration written to `~/.gemini/config/mcp_config.json`.

Remote servers use `serverUrl`; `url` and `httpUrl` are accepted for migration and converted automatically. `enabled` is accepted and converted to `disabled`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  filesystem = {
    args = [
      "-y"
      "@modelcontextprotocol/server-filesystem"
      "/tmp"
    ];
    command = "npx";
  };
  github = {
    serverUrl = "https://api.githubcopilot.com/mcp/";
  };
}
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.mutableSettings`

Whether to merge native Antigravity settings and MCP servers into writable files during activation. This does not support the legacy Gemini CLI configuration or a Gemini CLI package. Gemini CLI supports a separate read-only system settings layer via `GEMINI_CLI_SYSTEM_SETTINGS_PATH` instead.

Declared values, including permission arrays, take precedence over existing values. Unset permission lists preserve saved grants; an explicit list replaces the saved list, including an empty list. MCP files accept comments and trailing commas, but are written as JSON without comments or original formatting. Removing a declaration does not remove it from the file. Switching back to immutable settings only removes byte-identical files; changed files require backup or removal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.permissions`

Antigravity CLI fine-grained permissions written to `programs.antigravity-cli.settings.permissions`. Unspecified lists default to empty lists in immutable and legacy mode. In mutable native mode, unspecified lists default to null instead. Null lists are omitted from the file, preserving saved values in mutable mode; an explicit empty list clears the saved list.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  allow = [ "command(git)" ];
  deny = [ "command(rm -rf)" ];
  ask = [ "command(*)" ];
}
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.permissions.allow`

Permissions to allow without prompting.

**Type:** `null or (list of string)`

**Default:**

`null` in mutable native mode, otherwise `[ ]`.

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.permissions.ask`

Permissions to ask before using.

**Type:** `null or (list of string)`

**Default:**

`null` in mutable native mode, otherwise `[ ]`.

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.permissions.deny`

Permissions to deny without prompting.

**Type:** `null or (list of string)`

**Default:**

`null` in mutable native mode, otherwise `[ ]`.

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.policies`

An attribute set of Gemini CLI policy definitions to create in `~/.gemini/policies/` when [`programs.antigravity-cli.package`](#programsantigravity-clipackage) is a `gemini-cli` package.

Antigravity CLI configures permissions in `programs.antigravity-cli.settings.permissions` or [`programs.antigravity-cli.permissions`](#programsantigravity-clipermissions).

**Type:** `attribute set of (absolute path or TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "my-rules" = {
    rule = [
      {
        toolName = "run_shell_command";
        commandPrefix = "git ";
        decision = "ask_user";
        priority = 100;
      }
    ];
  };
  "other-rules" = ./path/to/rules.toml;
}
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.settings`

Configuration written to `~/.gemini/antigravity-cli/settings.json`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  altScreenMode = "always";
  artifactReviewPolicy = "agent-decides";
  colorScheme = "tokyo night";
  toolPermission = "proceed-in-sandbox";
}
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.skills`

Custom skills for Antigravity CLI.

This option can be either:

- An attribute set defining skills
- A path to a directory containing skill folders

If an attribute set is used, the attribute name becomes the skill directory name, and the value is either:

- Inline content as a string (creates `~/.gemini/antigravity-cli/skills/<name>/SKILL.md`)
- A path to a file (creates `~/.gemini/antigravity-cli/skills/<name>/SKILL.md`)
- A path to a directory (symlinks `~/.gemini/antigravity-cli/skills/<name>/` to that directory)

If a path is used, it is expected to contain one folder per skill name, each containing a `SKILL.md`. The directory is symlinked to `~/.gemini/antigravity-cli/skills/`.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

````nix
{
  xlsx = ./skills/xlsx/SKILL.md;
  data-analysis = ./skills/data-analysis;
  pdf-processing = ''
    ---
    name: pdf-processing
    description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
    ---

    # PDF Processing

    ## Quick start

    Use pdfplumber to extract text from PDFs:

    ```python
    import pdfplumber

    with pdfplumber.open("document.pdf") as pdf:
        text = pdf.pages[0].extract_text()
    ```
  '';
}
````

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)

## `programs.antigravity-cli.useLegacyGeminiConfig`

Whether to write configuration to the legacy Gemini CLI locations.

This is enabled automatically when [`programs.antigravity-cli.package`](#programsantigravity-clipackage) is a `gemini-cli` package.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/antigravity-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/antigravity-cli.nix)
