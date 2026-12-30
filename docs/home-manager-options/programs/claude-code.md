---
title: "programs.claude-code"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/claude-code.html"
license: "MIT"
options: 21
---

# programs.claude-code

## `programs.claude-code.enable`

Whether to enable Claude Code, Anthropic's official CLI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into [`programs.claude-code.mcpServers`](#programsclaude-codemcpservers).

Note: Settings defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with [`programs.claude-code.mcpServers`](#programsclaude-codemcpservers), with Claude Code servers taking precedence.

Servers marked disabled (via `enabled = false` or `disabled = true`) are still written to `.mcp.json` but rejected through `disabledMcpjsonServers` in `settings.json`, since Claude Code has no per-server `enabled` field. This keeps a disabled server present (and re-enableable) instead of dropping it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.package`

The claude-code package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.claude-code
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.agents`

Custom agents for Claude Code. The attribute name becomes the agent filename, and the value is either:

- Inline content as a string with frontmatter
- A path to a file containing the agent content with frontmatter Agents are stored in the `agents/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  code-reviewer = ''
    ---
    name: code-reviewer
    description: Specialized code review agent
    tools: Read, Edit, Grep
    ---

    You are a senior software engineer specializing in code reviews.
    Focus on code quality, security, and maintainability.
  '';
  documentation = ./agents/documentation.md;
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.agentsDir`

Path to a directory containing agent files for Claude Code. Agent files from this directory will be symlinked into the `agents/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./agents
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.commands`

Custom commands for Claude Code. The attribute name becomes the command filename, and the value is either:

- Inline content as a string
- A path to a file containing the command content Commands are stored in the `commands/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  changelog = ''
    ---
    allowed-tools: Bash(git log:*), Bash(git diff:*)
    argument-hint: [version] [change-type] [message]
    description: Update CHANGELOG.md with new entry
    ---
    Parse the version, change type, and message from the input
    and update the CHANGELOG.md file accordingly.
  '';
  fix-issue = ./commands/fix-issue.md;
  commit = ''
    ---
    allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)
    description: Create a git commit with proper message
    ---
    ## Context

    - Current git status: !`git status`
    - Current git diff: !`git diff HEAD`
    - Recent commits: !`git log --oneline -5`

    ## Task

    Based on the changes above, create a single atomic git commit with a descriptive message.
  '';
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.commandsDir`

Path to a directory containing command files for Claude Code. Command files from this directory will be symlinked into the `commands/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./commands
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.configDir`

Directory holding Claude Code's configuration files.

Defaults to `~/.claude`, matching the upstream `claude` CLI default, or `${config.xdg.configHome}/claude` when [`home.preferXdgDirectories`](../home.md#homepreferxdgdirectories) is enabled and [`home.stateVersion`](../home.md#homestateversion) is at least 26.11. The `CLAUDE_CONFIG_DIR` environment variable is exported automatically whenever the directory differs from the upstream default so the CLI reads configuration from the same location.

**Type:** `string`

**Default:**

```nix
if config.home.preferXdgDirectories && lib.versionAtLeast config.home.stateVersion "26.11" then
  "${config.xdg.configHome}/claude"
else
  "${config.home.homeDirectory}/.claude"
```

**Example:**

```nix
"${config.xdg.configHome}/claude"
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.context`

Global context for Claude Code.

The value is either:

- Inline content as a string
- A path to a file containing the content

The configured content is written to `CLAUDE.md` inside [`programs.claude-code.configDir`](#programsclaude-codeconfigdir) (default `~/.claude/CLAUDE.md`).

**Type:** `strings concatenated with "\n" or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
./claude-memory.md
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.hooks`

Custom hooks for Claude Code. The attribute name becomes the hook filename, and the value is either:

- Inline content as a string
- A path to a file containing the hook script content Hooks are stored in the `hooks/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir) and made executable.

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  pre-edit = ''
    #!/usr/bin/env bash
    echo "About to edit file: $1"
  '';
  post-commit = ./hooks/post-commit.sh;
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.hooksDir`

Path to a directory containing hook files for Claude Code. Hook files from this directory will be symlinked into the `hooks/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./hooks
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.lspServers`

LSP (Language Server Protocol) servers configuration.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  go = {
    args = [
      "serve"
    ];
    command = "gopls";
    extensionToLanguage = {
      ".go" = "go";
    };
  };
  typescript = {
    args = [
      "--stdio"
    ];
    command = "typescript-language-server";
    extensionToLanguage = {
      ".js" = "javascript";
      ".jsx" = "javascriptreact";
      ".ts" = "typescript";
      ".tsx" = "typescriptreact";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.marketplaces`

Custom marketplaces for Claude Code plugins. The attribute name becomes the marketplace name, and the value is either:

- A path to the marketplace directory
- The marketplace package, whether a nix package or the output of a fetcher

**Type:** `attribute set of (package or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  local-marketplace = ./my-local-marketplace;
  gh-marketplace = fetchFromGitHub {
    owner = "some-github-org";
    repo = "claude-marketplace";
    rev = "8a873a220b8427b25b03ce1a821593a24e098c34";
    sha256 = "5c2dce95122b5bb73fa547edabbb6c3061c2d193d11e51faecd4d22659e67279";
  };
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.mcpServers`

MCP (Model Context Protocol) servers configuration.

These values are written to the world-readable Nix store, so avoid putting secrets in `env`, `headers`, `args`, or `url`.

For a local `command` server that takes a secret through an environment variable, you can use [`programs.mcp.servers`](mcp.md#programsmcpservers) with `env.<NAME>.file = "/run/secrets/..."` and enable both [`programs.mcp.enable`](mcp.md#programsmcpenable) and [`programs.claude-code.enableMcpIntegration`](#programsclaude-codeenablemcpintegration). Home Manager then wraps the command so it reads the file at startup. This covers environment variables of local servers, not credentials in arguments, URLs, or headers.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  customTransport = {
    customOption = "value";
    timeout = 5000;
    type = "websocket";
    url = "wss://example.com/mcp";
  };
  database = {
    args = [
      "-y"
      "@bytebase/dbhub"
      "--dsn"
      "postgresql://localhost:5432/db"
    ];
    command = "npx";
    type = "stdio";
  };
  filesystem = {
    args = [
      "-y"
      "@modelcontextprotocol/server-filesystem"
      "/tmp"
    ];
    command = "npx";
    type = "stdio";
  };
  github = {
    type = "http";
    url = "https://api.githubcopilot.com/mcp/";
  };
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.mutableSettings`

Whether to merge declared settings and known marketplaces into writable files during activation. Declared values, including permission arrays, replace existing values; undeclared values and application-owned marketplace timestamps and auto-update flags are preserved. Comments and formatting are not preserved. Removing a declaration does not remove it from the file. Switching back to immutable settings requires backing up or removing the writable files. This does not manage application state in `~/.claude.json`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.outputStyles`

Custom output styles for Claude Code. The attribute name becomes the base of the output style filename. The value is either:

- Inline content as a string
- A path to a file In both cases, the contents will be written to `output-styles/<name>.md` inside [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  concise = ./output-styles/concise.md;
  detailed = ''
    # Detailed Output Style

    Contents will be used verbatim for the detailed output format.
  '';
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.plugins`

Plugins to use when running Claude Code. The attribute name becomes the plugin directory name, and the value is either:

- A path to the plugin directory
- The plugin package, whether a nix package or the output of a fetcher With Claude Code 2.1.157 or later, each plugin is symlinked into the `skills/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir) and loaded as a personal plugin, exposing its skills, agents, commands, hooks, and MCP servers. Versions 2.1.76 through 2.1.156 fall back to a legacy `--plugin-dir` wrapper, as do packages without detectable version metadata. Strict-parser subcommands such as `claude rc` may reject arguments from that compatibility path.

A plugin that lives in a subdirectory of a larger repository can be referenced through a store path, in which case only that subdirectory is linked and the surrounding repository is left out.

A plain list of plugins is still accepted but deprecated, since the directory name is then derived from each entry's base name and store paths produce unstable names such as `bxa1s0m3h4sh-source`.

**Type:** `(attribute set of (package or absolute path)) or list of (package or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my-local-plugin = ./my-local-plugin;
  claude-plugin = fetchFromGitHub {
    owner = "some-github-org";
    repo = "claude-plugin";
    rev = "779a68ebc2a75e4a184d2c87e5a43a758e6458a1";
    sha256 = "228fdd7e5908ea1d2f65218ecd9c71e1eefa0834d200d55fbb8bf8b5563acec0";
  };

  # A plugin can also be a subdirectory within a package source
  # (store path).
  nested-plugin = "${pkgs.some-package.src}/claude-plugin";
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.rules`

Modular rule files for Claude Code. The attribute name becomes the rule filename, and the value is either:

- Inline content as a string
- A path to a file containing the rule content Rules are stored in the `rules/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir). All markdown files in that directory are automatically loaded as project memory.

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  code-style = ''
    # Code Style Guidelines

    - Use consistent formatting
    - Follow language conventions
  '';
  testing = ''
    # Testing Conventions

    - Write tests for all new features
    - Maintain test coverage above 80%
  '';
  security = ./rules/security.md;
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.rulesDir`

Path to a directory containing rule files for Claude Code. Rule files from this directory will be symlinked into the `rules/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir). All markdown files in this directory are automatically loaded as project memory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./rules
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.settings`

JSON configuration for Claude Code settings.json

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hooks = {
    PostToolUse = [
      {
        hooks = [
          {
            command = "nix fmt $(jq -r '.tool_input.file_path' <<< '$CLAUDE_TOOL_INPUT')";
            type = "command";
          }
        ];
        matcher = "Edit|MultiEdit|Write";
      }
    ];
    PreToolUse = [
      {
        hooks = [
          {
            command = "echo 'Running command: $CLAUDE_TOOL_INPUT'";
            type = "command";
          }
        ];
        matcher = "Bash";
      }
    ];
  };
  includeCoAuthoredBy = false;
  model = "claude-3-5-sonnet-20241022";
  permissions = {
    additionalDirectories = [
      "../docs/"
    ];
    allow = [
      "Bash(git diff:*)"
      "Edit"
    ];
    ask = [
      "Bash(git push:*)"
    ];
    defaultMode = "acceptEdits";
    deny = [
      "WebFetch"
      "Bash(curl:*)"
      "Read(./.env)"
      "Read(./secrets/**)"
    ];
    disableBypassPermissionsMode = "disable";
  };
  statusLine = {
    command = "input=$(cat); echo \"[$(echo \"$input\" | jq -r '.model.display_name')] 📁 $(basename \"$(echo \"$input\" | jq -r '.workspace.current_dir')\")\"";
    padding = 0;
    type = "command";
  };
  theme = "dark";
}
```

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)

## `programs.claude-code.skills`

Custom skills for Claude Code.

This option can be either:

- An attribute set defining skills
- A path to a directory containing skill folders

If an attribute set is used, the attribute name becomes the skill directory name, and the value is either:

- Inline content as a string (creates `skills/<name>/SKILL.md`)
- A path to a file (creates `skills/<name>/SKILL.md`)
- A path to a directory (creates `skills/<name>/` with all files)

This also accepts Nix store paths, for example a skill directory from a package.

If a path is used, it is expected to contain one folder per skill name, each containing a `SKILL.md`. The directory is symlinked into the `skills/` subdirectory of [`programs.claude-code.configDir`](#programsclaude-codeconfigdir).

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

  # A skill can also be a subdirectory within a package source (store path)
  beads = "${pkgs.beads.src}/claude-plugin/skills/beads";
}
````

**Declared in:** [home-manager/modules/programs/claude-code/options.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/claude-code/options.nix)
