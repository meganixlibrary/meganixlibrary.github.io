---
title: "programs.github-copilot-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/github-copilot-cli.html"
license: "MIT"
options: 12
---

# programs.github-copilot-cli

## `programs.github-copilot-cli.enable`

Whether to enable GitHub Copilot CLI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into [`programs.github-copilot-cli.mcpServers`](#programsgithub-copilot-climcpservers).

Servers defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with [`programs.github-copilot-cli.mcpServers`](#programsgithub-copilot-climcpservers), with the latter taking precedence. Disabled servers (where `disabled = true`) are excluded from the generated configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.package`

The github-copilot-cli package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.github-copilot-cli
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.agents`

Custom agents for GitHub Copilot CLI.

This option can either be:

- An attribute set defining agents
- A path to a directory containing multiple agent files

If an attribute set is used, the attribute name becomes the agent filename, and the value is either:

- Inline content as a string (creates `${configDir}/agents/<name>.agent.md`)
- A path to a file (creates `${configDir}/agents/<name>.agent.md`)

If a path is used, it is expected to contain agent files. The directory is symlinked to `${configDir}/agents/`.

See <https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#custom-agents-reference> for the documentation.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path or string)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  code-reviewer = ''
    ---
    description: High signal code review for logic, security, and test gaps.
    tools: ["*"]
    ---

    Review the current changes and report only actionable findings.
  '';
  documentation = ./agents/documentation.agent.md;
}
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.configDir`

Directory holding Copilot CLI configuration files such as `settings.json`, `mcp-config.json`, `lsp-config.json`, and `copilot-instructions.md`.

Defaults to `${config.xdg.configHome}/copilot` when [`home.preferXdgDirectories`](../home.md#homepreferxdgdirectories) is enabled and to `~/.copilot` otherwise. The `COPILOT_HOME` environment variable is exported automatically whenever the directory differs from the upstream default of `~/.copilot`.

See <https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference#changing-the-location-of-the-configuration-directory>.

**Type:** `string`

**Default:**

```nix
if config.home.preferXdgDirectories then
  "${config.xdg.configHome}/copilot"
else
  "${config.home.homeDirectory}/.copilot"
```

**Example:**

```nix
"${config.xdg.configHome}/copilot"
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.context`

Global instructions for GitHub Copilot CLI.

The value is either:

- Inline content as a string
- A path to a file containing the content

The configured content is written to `copilot-instructions.md` inside [`programs.github-copilot-cli.configDir`](#programsgithub-copilot-cliconfigdir).

**Type:** `strings concatenated with "\n" or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
''
  Review the current workspace before making edits.
  Prefer actionable findings over general commentary.
''
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.lspServers`

LSP (Language Server Protocol) server configurations written to `lsp-config.json` inside [`programs.github-copilot-cli.configDir`](#programsgithub-copilot-cliconfigdir).

Each attribute defines a server entry under `lspServers` in the config file. Supported fields include:

- `command` — command used to start the LSP server
- `args` — arguments passed to the command
- `fileExtensions` — map of file extensions to language IDs
- `env` — environment variables for the server process
- `rootUri` — server root directory relative to the Git root
- `initializationOptions` — custom startup options
- `requestTimeoutMs` — request timeout in milliseconds

Language server packages are not installed automatically. Add them to [`home.packages`](../home.md#homepackages) when needed.

See <https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/add-lsp-servers> for the documentation.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  typescript = {
    command = "typescript-language-server";
    args = [ "--stdio" ];
    fileExtensions = {
      ".ts" = "typescript";
      ".tsx" = "typescriptreact";
      ".js" = "javascript";
      ".jsx" = "javascriptreact";
    };
  };
  python = {
    command = lib.getExe' pkgs.pyright "pyright-langserver";
    args = [ "--stdio" ];
    fileExtensions = {
      ".py" = "python";
      ".pyw" = "python";
      ".pyi" = "python";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.mcpServers`

MCP server configurations written to `mcp-config.json` inside [`programs.github-copilot-cli.configDir`](#programsgithub-copilot-cliconfigdir).

Each attribute defines a server entry under `mcpServers` in the config file. Supported server types:

- `local` — starts a local process via stdio (`command`, optional `args`, `env`)
- `http` — connects to a remote HTTP server (`url`, optional `headers`)
- `sse` — legacy HTTP with Server-Sent Events (same structure as `http`)

The `tools` field accepts `["*"]` to enable all tools or a list of specific tool names.

These values are written to the world-readable Nix store, so avoid putting API keys or tokens in `headers`, `env`, or other values. For a local server that reads a secret from an environment variable, you can set `env.<NAME>.file = "/run/secrets/..."` instead; Home Manager then wraps the command so it reads the file at startup.

See <https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers> for the documentation.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  playwright = {
    type = "local";
    command = "npx";
    args = [ "@playwright/mcp@latest" ];
    tools = [ "*" ];
  };
  context7 = {
    type = "http";
    url = "https://mcp.context7.com/mcp";
    tools = [ "*" ];
  };
}
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.mutableSettings`

Whether to merge [`programs.github-copilot-cli.settings`](#programsgithub-copilot-clisettings) into a writable `settings.json` at activation instead of linking it from the Nix store.

A store-linked file prevents the CLI from saving settings normally. Versions that replace the file when saving a model or theme replace the link, causing a collision on the next activation.

When enabled, declared values take precedence over existing values, keys later removed from [`programs.github-copilot-cli.settings`](#programsgithub-copilot-clisettings) stay in the file, and comments and formatting are not preserved. Turning the option off links the file again. A merged file is replaced automatically only when it is byte-identical to the declared settings. Other files are left to the normal collision and backup handling. If the remaining settings are empty, the file is left unmanaged.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.settings`

Configuration written to `settings.json` inside [`programs.github-copilot-cli.configDir`](#programsgithub-copilot-cliconfigdir). See [`programs.github-copilot-cli.mutableSettings`](#programsgithub-copilot-climutablesettings) for how the file is managed. Empty settings leave the file unmanaged.

Trusted folders (`trusted_folders`, `trustedFolders`) are not user settings: Copilot CLI keeps them in its own state, so they are left out of the file. Use [`programs.github-copilot-cli.trustedFolders`](#programsgithub-copilot-clitrustedfolders) instead.

Known configuration keys include:

- `model` — AI model selection
- `effortLevel` — reasoning effort for capable models
- `theme` — `"default"`, `"dim"`, `"high-contrast"`, or `"colorblind"`
- `mouse` — enable mouse support (default: `true`)
- `banner` — frequency of animated banner display
- `renderMarkdown` — markdown rendering toggle (default: `true`)
- `screenReader` — accessibility optimizations (default: `false`)
- `autoUpdate` — automatic CLI updates (default: `true`)
- `stream` — token-by-token response streaming (default: `true`)
- `includeCoAuthoredBy` — agent commit attribution (default: `true`)
- `respectGitignore` — exclude gitignored files from file picker
- `allowedUrls`, `deniedUrls` — URL allowlists/blocklists
- `logLevel` — log verbosity
- `disableAllHooks` — global hook disable toggle
- `hooks` — inline hook definitions
- `enabledFeatureFlags` — enable or disable specific feature flags

See <https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference> for the documentation.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autoUpdate = false;
  model = "claude-sonnet-4-5";
  renderMarkdown = true;
  theme = "default";
}
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.skills`

Custom skills for GitHub Copilot CLI.

This option can be either:

- An attribute set defining skills
- A path to a directory containing skill folders

If an attribute set is used, the attribute name becomes the skill directory name, and the value is either:

- Inline content as a string (creates `${configDir}/skills/<name>/SKILL.md`)
- A path to a file (creates `${configDir}/skills/<name>/SKILL.md`)
- A path to a directory (symlinks `${configDir}/skills/<name>/` to that directory)

If a path is used, it is expected to contain one folder per skill name, each containing a `SKILL.md`. The directory is symlinked to `${configDir}/skills/`.

See <https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#skills-reference> for the documentation.

**Type:** `(attribute set of (strings concatenated with "\n" or absolute path or string)) or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  data-analysis = ./skills/data-analysis;
  release-notes = ''
    ---
    name: release-notes
    description: Draft release notes from commits and pull requests.
    ---

    Summarize user-visible changes and call out migrations.
  '';
}
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)

## `programs.github-copilot-cli.trustedFolders`

Folders Copilot CLI trusts without asking.

Copilot CLI keeps trusted folders in its own state file, `config.json` inside [`programs.github-copilot-cli.configDir`](#programsgithub-copilot-cliconfigdir), which it also uses for login and plugin state. These folders are merged into its `trustedFolders` list at activation, and the rest of the file is left alone. Folders trusted from inside Copilot CLI are kept, and removing a folder here does not untrust it.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "${config.home.homeDirectory}/projects" ]
```

**Declared in:** [home-manager/modules/programs/github-copilot-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/github-copilot-cli.nix)
