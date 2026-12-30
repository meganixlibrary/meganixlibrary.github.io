---
title: "programs.pi-coding-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pi-coding-agent.html"
license: "MIT"
options: 10
---

# programs.pi-coding-agent

## `programs.pi-coding-agent.enable`

Whether to enable pi-coding-agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.package`

The pi-coding-agent package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pi-coding-agent
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.appendSystem`

Additional instructions appended to Pi Coding Agent's system prompt.

The value is either:

- Inline content as a string
- A path to a file containing the content

The configured content is written to `APPEND_SYSTEM.md` inside [`programs.pi-coding-agent.configDir`](#programspi-coding-agentconfigdir) (default `~/.pi/agent/APPEND_SYSTEM.md`).

A project-local `.pi/APPEND_SYSTEM.md` takes precedence over this file.

**Type:** `strings concatenated with "\n" or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
./pi-append-system.md
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.configDir`

Directory holding Pi Coding Agent's configuration files.

Defaults to `~/.pi/agent`, matching the upstream `pi` CLI default. The `PI_CODING_AGENT_DIR` environment variable is exported automatically whenever the directory differs from this default so the CLI reads configuration from the same location.

**Type:** `string`

**Default:**

```nix
"${config.home.homeDirectory}/.pi/agent"
```

**Example:**

```nix
"${config.xdg.configHome}/pi/agent"
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.context`

Global context for Pi Coding Agent.

The value is either:

- Inline content as a string
- A path to a file containing the content

The configured content is written to `AGENTS.md` inside [`programs.pi-coding-agent.configDir`](#programspi-coding-agentconfigdir) (default `~/.pi/agent/AGENTS.md`).

**Type:** `strings concatenated with "\n" or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
./pi-context.md
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.extraPackages`

Extra packages available to Pi Coding Agent. These are added to the PATH of the wrapped pi binary.

Needed for packages installed by pi (e.g. `npm:@termdraw/pi` requires `npm` and `bun`).

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.nodejs pkgs.bun ]
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.keybindings`

Keybindings configuration written to `~/.pi/agent/keybindings.json`. See <https://pi.dev/docs/latest/keybindings> for the documentation.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "tui.editor.cursorDown" = [
    "down"
    "ctrl+n"
  ];
  "tui.editor.cursorUp" = [
    "up"
    "ctrl+p"
  ];
  "tui.editor.deleteWordBackward" = [
    "ctrl+w"
    "alt+backspace"
  ];
}
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.models`

Custom model providers written to `~/.pi/agent/models.json`.

Each provider entry may contain `baseUrl`, `api`, `apiKey`, `compat`, and a `models` list with `id`, `name`, `reasoning`, etc.

See <https://pi.dev/docs/latest/models> for the documentation.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  providers = {
    ollama = {
      api = "openai-completions";
      apiKey = "ollama";
      baseUrl = "http://localhost:11434/v1";
      models = [
        {
          id = "llama3.1:8b";
        }
      ];
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.mutableSettings`

Keep settings.json writable. Packages are matched by npm name or Git repository, ignoring versions and refs. Declared entries replace matching entries in place; other entries keep their relative order. Local paths are resolved lexically against the configuration directory, without following symlinks. Home-relative paths and local file URLs are also supported. Unsupported Git source forms cause activation to fail rather than leave a stale pin. The enabledModels list is replaced as a whole when declared. Other configuration files remain immutable.

Declared values take precedence on activation. Removing a declaration does not remove it from the existing file. Stop the application before activation to avoid concurrent writes. Comments and formatting are not preserved. Switching back to immutable configuration uses Home Manager's normal file collision handling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)

## `programs.pi-coding-agent.settings`

Configuration written to `~/.pi/agent/settings.json`. See <https://pi.dev/docs/latest/settings> for the documentation.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  compaction = {
    enabled = true;
    keepRecentTokens = 20000;
    reserveTokens = 16384;
  };
  defaultModel = "claude-sonnet-4-20250514";
  defaultProvider = "anthropic";
  defaultThinkingLevel = "medium";
  enabledModels = [
    "claude-*"
    "gpt-4o"
  ];
  packages = [
    "npm:@termdraw/pi"
    "npm:pi-mcp-adapter"
  ];
  retry = {
    enabled = true;
    maxRetries = 3;
  };
  theme = "dark";
}
```

**Declared in:** [home-manager/modules/programs/pi-coding-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pi-coding-agent.nix)
