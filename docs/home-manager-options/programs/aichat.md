---
title: "programs.aichat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aichat.html"
license: "MIT"
options: 4
---

# programs.aichat

## `programs.aichat.enable`

Whether to enable aichat, an All-in-one LLM CLI tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aichat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aichat.nix)

## `programs.aichat.package`

The aichat package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aichat
```

**Declared in:** [home-manager/modules/programs/aichat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aichat.nix)

## `programs.aichat.agents`

Agent-specific configurations. See <https://github.com/sigoden/aichat/wiki/Configuration-Guide#agent-specific> for supported values.

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  llama = {
    model = "llama3.2:latest";
    temperature = 0.5;
    use_tools = "web_search";
  };
  openai = {
    agent_prelude = "default";
    model = "openai:gpt-4o";
    temperature = 0.5;
    top_p = 0.7;
    use_tools = "fs,web_search";
  };
}
```

**Declared in:** [home-manager/modules/programs/aichat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aichat.nix)

## `programs.aichat.settings`

Configuration written to `$XDG_CONFIG_HOME/aichat/config.yaml` on Linux or on Darwin if [`xdg.enable`](../xdg.md#xdgenable) is set, otherwise `~/Library/Application Support/aichat/config.yaml`. See <https://github.com/sigoden/aichat/blob/main/config.example.yaml> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  model = "ollama:mistral-small3.1:latest";
  clients = [
    {
      type = "openai-compatible";
      name = "ollama";
      api_base = "http://localhost:11434/v1";
      models = [
        {
          name = "mistral-small3.1:latest";
          supports_function_calling = true;
          supports_vision = true;
        }
      ];
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/aichat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aichat.nix)
