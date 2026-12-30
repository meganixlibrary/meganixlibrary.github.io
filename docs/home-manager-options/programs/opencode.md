---
title: "programs.opencode"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/opencode.html"
license: "MIT"
options: 21
---

# programs.opencode

## `programs.opencode.enable`

Whether to enable opencode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into `programs.opencode.settings.mcp`.

Note: Settings defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with `programs.opencode.settings.mcp`, with OpenCode settings taking precedence.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.package`

The opencode package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.opencode
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.agents`

Custom agents for opencode.

This option can either be:

- An attribute set defining agents
- A path to a directory containing multiple agent files

If an attribute set is used, the attribute name becomes the agent filename, and the value is either:

- Inline content as a string (creates `opencode/agents/<name>.md`)
- A path to a file (creates `opencode/agents/<name>.md`)

If a path is used, it is expected to contain agent files. The directory is symlinked to `$XDG_CONFIG_HOME/opencode/agents/`.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  code-reviewer = ''
    # Code Reviewer Agent

    You are a senior software engineer specializing in code reviews.
    Focus on code quality, security, and maintainability.

    ## Guidelines
    - Review for potential bugs and edge cases
    - Check for security vulnerabilities
    - Ensure code follows best practices
    - Suggest improvements for readability and performance
  '';
  documentation = ./agents/documentation.md;
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.cli`

CLI-specific configuration written to `$XDG_CONFIG_HOME/opencode/cli.json`.

This includes theme, tabs, diffs, sessions, keybinds, and other terminal-client settings. See <https://opencode.ai/v2/docs/cli/config> for the documentation.

Note that `"$schema": "https://opencode.ai/v2/cli.json"` is automatically added.

OpenCode 2 reads this file and rewrites it when settings are changed from the TUI. If OpenCode has already created `cli.json`, back up or move the app-owned file before enabling this option, or enable [`programs.opencode.mutableSettings`](#programsopencodemutablesettings) to keep declarative settings in a separate layer.

OpenCode 1 reads `tui.json` instead; use [`programs.opencode.tui`](#programsopencodetui) for OpenCode 1.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  tabs = {
    mode = "auto";
  };
  theme = {
    mode = "system";
    name = "system";
  };
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.commands`

Custom commands for opencode.

This option can either be:

- An attribute set defining commands
- A path to a directory containing multiple command files

If an attribute set is used, the attribute name becomes the command filename, and the value is either:

- Inline content as a string (creates `opencode/commands/<name>.md`)
- A path to a file (creates `opencode/commands/<name>.md`)

If a path is used, it is expected to contain command files. The directory is symlinked to `$XDG_CONFIG_HOME/opencode/commands/`.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  changelog = ''
    # Update Changelog Command

    Update CHANGELOG.md with a new entry for the specified version.
    Usage: /changelog [version] [change-type] [message]
  '';
  fix-issue = ./commands/fix-issue.md;
  commit = ''
    # Commit Command

    Create a git commit with proper message formatting.
    Usage: /commit [message]
  '';
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.context`

Global context for OpenCode.

The value is either:

- Inline content as a string
- A path to a file containing the content

The configured content is written to `$XDG_CONFIG_HOME/opencode/AGENTS.md`.

**Type:** `strings concatenated with "\n" or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # TypeScript Project Rules

  ## External File Loading

  CRITICAL: When you encounter a file reference (e.g., @rules/general.md), use your Read tool to load it on a need-to-know basis. They're relevant to the SPECIFIC task at hand.

  Instructions:

  - Do NOT preemptively load all references - use lazy loading based on actual need
  - When loaded, treat content as mandatory instructions that override defaults
  - Follow references recursively when needed

  ## Development Guidelines

  For TypeScript code style and best practices: @docs/typescript-guidelines.md
  For React component architecture and hooks patterns: @docs/react-patterns.md
  For REST API design and error handling: @docs/api-standards.md
  For testing strategies and coverage requirements: @test/testing-guidelines.md

  ## General Guidelines

  Read the following file immediately as it's relevant to all workflows: @rules/general-guidelines.md.
''
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.extraPackages`

Extra packages available to OpenCode.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.uv ]
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.mutableSettings`

Whether to leave `$XDG_CONFIG_HOME/opencode/opencode.json`, `$XDG_CONFIG_HOME/opencode/cli.json`, and `$XDG_CONFIG_HOME/opencode/tui.json` writable by OpenCode.

When enabled, declarative settings, CLI settings, and TUI settings are written to `$XDG_CONFIG_HOME/opencode/home-manager.json`, `$XDG_CONFIG_HOME/opencode/home-manager-cli.json`, and `$XDG_CONFIG_HOME/opencode/home-manager-tui.json`. Declarative settings and TUI settings are loaded through `OPENCODE_CONFIG` and `OPENCODE_TUI_CONFIG`. CLI settings are loaded through `OPENCODE_CLI_CONFIG_CONTENT` because OpenCode 2 does not provide a path selector for `cli.json`; the generated `home-manager-cli.json` layer contains the same content for inspection and validation. Declarative settings override global user settings; project settings can still override them. `OPENCODE_TUI_CONFIG` requires OpenCode 1.2.15 or later and is ignored by OpenCode 2. `OPENCODE_CLI_CONFIG_CONTENT` requires OpenCode 2.

These variables are set through [`home.sessionVariables`](../home.md#homesessionvariables) and must reach OpenCode launches outside the web service for declarative settings to be loaded. The web service receives them automatically.

Disabling this option restores Home Manager management of the main files. If OpenCode has created those files, activation reports the normal file collision; back up or move the app-owned files before switching back. OpenCode can also create `$XDG_CONFIG_HOME/opencode/opencode.jsonc`, which takes precedence over the managed `opencode.json` without causing a collision. Back up and move that file, or reconcile its contents with your declarations, before disabling this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.settings`

Configuration written to `$XDG_CONFIG_HOME/opencode/opencode.json`. See <https://opencode.ai/docs/config/> for the documentation.

Attribute sets containing ordered `lib.hm.dag.entryBefore` or `lib.hm.dag.entryAfter` values are rendered in topological order, with raw sibling values treated as unordered entries. This is useful for OpenCode permission rules, where the last matching rule wins.

The `plugin` key accepts a list of plugin references: local paths to plugin directories or files, derivations (e.g. `fetchFromGitHub`), string paths into derivations, or names of external plugins fetched and built by OpenCode.

Note, `"$schema": "https://opencode.ai/config.json"` is automatically added to the configuration.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autoshare = false;
  autoupdate = true;
  model = "anthropic/claude-sonnet-4-20250514";
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.skills`

Custom skills for OpenCode.

This option can be either:

- An attribute set defining skills
- A path to a directory containing skill folders

If an attribute set is used, the attribute name becomes the skill directory name, and the value is either:

- Inline content as a string (creates `opencode/skills/<name>/SKILL.md`)
- A path to a file (creates `opencode/skills/<name>/SKILL.md`)
- A path to a directory (creates `opencode/skills/<name>/` with all files)

This also accepts Nix store paths, for example a skill directory from a package.

If a path is used, it is expected to contain one folder per skill name, each containing a `SKILL.md`. The directory is symlinked to `$XDG_CONFIG_HOME/opencode/skills/`.

See <https://opencode.ai/docs/skills/> for the documentation.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path or string)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  git-release = ''
    ---
    name: git-release
    description: Create consistent releases and changelogs
    ---

    ## What I do

    - Draft release notes from merged PRs
    - Propose a version bump
    - Provide a copy-pasteable `gh release create` command
  '';

  # A skill can also be a directory containing SKILL.md and other files.
  data-analysis = ./skills/data-analysis;

  # A skill can also be a subdirectory within a package source (store path)
  beads = "${pkgs.beads.src}/claude-plugin/skills/beads";
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.themes`

Custom themes for opencode.

This option can either be:

- An attribute set defining themes
- A path to a directory containing multiple theme files

If an attribute set is used, the attribute name becomes the theme filename, and the value is either:

- An attribute set that is converted to a JSON file (creates `opencode/themes/<name>.json`)
- A path to a file (creates `opencode/themes/<name>.json`)

If a path is used, it is expected to contain theme files. The directory is symlinked to `$XDG_CONFIG_HOME/opencode/themes/`.

Set `programs.opencode.tui.theme` to enable the custom theme. See <https://opencode.ai/docs/themes/> for the documentation.

**Type:** `(attribute set of (JSON value or absolute path)) or absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.tools`

Custom tools for opencode.

This option can either be:

- An attribute set defining tools
- A path to a directory containing multiple tool files

If an attribute set is used, the attribute name becomes the tool filename, and the value is either:

- Inline content as a string (creates `opencode/tools/<name>.ts`)
- A path to a file (creates `opencode/tools/<name>.ts` or `opencode/tools/<name>.js`)

If a path is used, it is expected to contain tool files. The directory is symlinked to `$XDG_CONFIG_HOME/opencode/tools/`.

See <https://opencode.ai/docs/tools/> for the documentation.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  database-query = ''
    import { tool } from "@opencode-ai/plugin"

    export default tool({
      description: "Query the project database",
      args: {
        query: tool.schema.string().describe("SQL query to execute"),
      },
      async execute(args) {
        // Your database logic here
        return `Executed query: ${args.query}`
      },
    })
  '';

  # Or reference an existing file
  api-client = ./tools/api-client.ts;
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.tui`

TUI-specific configuration written to `$XDG_CONFIG_HOME/opencode/tui.json`.

This includes theme, keybinds, scroll settings, and other TUI-only options. See <https://opencode.ai/docs/tui#configure> for the documentation.

Note that `"$schema": "https://opencode.ai/tui.json"` is automatically added.

Since OpenCode v1.2.15, TUI settings must be in a separate tui.json file. Settings like `theme`, `keybinds`, and `tui` in [`programs.opencode.settings`](#programsopencodesettings) are deprecated and should be moved here.

OpenCode 2 no longer reads `tui.json` and uses a single global `cli.json` instead. Use [`programs.opencode.cli`](#programsopencodecli) with OpenCode 2; this option remains for OpenCode 1.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  keybinds = {
    leader = "alt+b";
  };
  theme = "system";
}
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.validateFiles`

Whether to validate the generated configuration files (`$XDG_CONFIG_HOME/opencode/opencode.json`, `$XDG_CONFIG_HOME/opencode/cli.json`, and `$XDG_CONFIG_HOME/opencode/tui.json`) against the corresponding OpenCode JSON schemas of the configured package ([`programs.opencode.package`](#programsopencodepackage), `config.json`, `cli.json`, and `tui.json` from `passthru.jsonschema`) using `check-jsonschema`. When [`programs.opencode.mutableSettings`](#programsopencodemutablesettings) is enabled, validation applies to the generated `home-manager.json`, `home-manager-cli.json`, and `home-manager-tui.json` layers instead of the writable user files.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.validateFiles.cli`

Whether to enable the validation of the generated configuration file (`$XDG_CONFIG_HOME/opencode/cli.json`, or `home-manager-cli.json` when mutable configuration is enabled) against the corresponding OpenCode JSON schema of the configured package using `check-jsonschema`. This requires an OpenCode 2 package. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.validateFiles.config`

Whether to enable the validation of the generated configuration file (`$XDG_CONFIG_HOME/opencode/opencode.json`, or `home-manager.json` when mutable configuration is enabled) against the corresponding OpenCode JSON schema of the configured package using `check-jsonschema`. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.validateFiles.tui`

Whether to enable the validation of the generated configuration file (`$XDG_CONFIG_HOME/opencode/tui.json`, or `home-manager-tui.json` when mutable configuration is enabled) against the corresponding OpenCode JSON schema of the configured package using `check-jsonschema`. This requires an OpenCode 1 package; OpenCode 2 no longer ships a `tui.json` schema. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.web.enable`

Whether to enable opencode web service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.web.environmentFile`

Path to a file containing environment variables for the opencode web service, in the format of an EnvironmentFile as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) (i.e. `KEY=VALUE` pairs, one per line).

This is the recommended way to set `OPENCODE_SERVER_PASSWORD` without exposing the secret value in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/opencode-web"
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)

## `programs.opencode.web.extraArgs`

Extra arguments to pass to the opencode serve command.

These arguments override the "server" options defined in the configuration file. See <https://opencode.ai/docs/web/#config-file> for available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--hostname"
  "0.0.0.0"
  "--port"
  "4096"
  "--mdns"
  "--cors"
  "https://example.com"
  "--cors"
  "http://localhost:3000"
  "--print-logs"
  "--log-level"
  "DEBUG"
]
```

**Declared in:** [home-manager/modules/programs/opencode.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opencode.nix)
