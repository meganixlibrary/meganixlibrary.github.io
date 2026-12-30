---
title: "programs.crush"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/crush.html"
license: "MIT"
options: 5
---

# programs.crush

## `programs.crush.enable`

Whether to enable Crush, Charm's coding agent for the terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/crush.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/crush.nix)

## `programs.crush.enableMcpIntegration`

Whether to integrate the MCP servers config from [`programs.mcp.servers`](mcp.md#programsmcpservers) into `programs.crush.settings.mcp`.

Note: Settings defined in [`programs.mcp.servers`](mcp.md#programsmcpservers) are merged with `programs.crush.settings.mcp`, with Crush settings taking precedence.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/crush.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/crush.nix)

## `programs.crush.package`

The crush package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.crush
```

**Declared in:** [home-manager/modules/programs/crush.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/crush.nix)

## `programs.crush.settings`

Configuration written to `$XDG_CONFIG_HOME/crush/crush.json`. See <https://github.com/charmbracelet/crush> for the documentation.

Crush expands `$VAR` and `$(command)` in configuration values, so secrets can be read at startup instead of being written to the Nix store.

Note, `"$schema": "https://charm.land/crush.json"` is automatically added to the configuration.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  models.large = {
    model = "claude-sonnet-4-20250514";
    provider = "anthropic";
  };
  providers.deepseek = {
    type = "openai-compat";
    base_url = "https://api.deepseek.com/v1";
    api_key = "$(cat /run/secrets/deepseek-api-key)";
    models = [
      {
        id = "deepseek-chat";
        name = "Deepseek V3";
      }
    ];
  };
  lsp.nix.command = "nil";
  options.disabled_tools = [ "sourcegraph" ];
  permissions.allowed_tools = [ "view" ];
}
```

**Declared in:** [home-manager/modules/programs/crush.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/crush.nix)

## `programs.crush.skills`

Agent Skills for Crush.

This option can be either:

- An attribute set defining skills
- A path to a directory containing skill folders

If an attribute set is used, the attribute name becomes the skill directory name, and the value is either:

- Inline content as a string (creates `crush/skills/<name>/SKILL.md`)
- A path to a file (creates `crush/skills/<name>/SKILL.md`)
- A path to a directory (creates `crush/skills/<name>/` with all files)

This also accepts Nix store paths, for example a skill directory from a package.

If a path is used, it is expected to contain one folder per skill name, each containing a `SKILL.md`. The directory is symlinked to `$XDG_CONFIG_HOME/crush/skills/`.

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
  '';

  # A skill can also be a directory containing SKILL.md and other files.
  data-analysis = ./skills/data-analysis;
}
```

**Declared in:** [home-manager/modules/programs/crush.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/crush.nix)
