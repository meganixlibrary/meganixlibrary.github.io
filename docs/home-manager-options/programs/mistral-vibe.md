---
title: "programs.mistral-vibe"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mistral-vibe.html"
license: "MIT"
options: 3
---

# programs.mistral-vibe

## `programs.mistral-vibe.enable`

Whether to enable Mistral Vibe, Mistral's open-source CLI coding assistant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mistral-vibe.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mistral-vibe.nix)

## `programs.mistral-vibe.package`

The mistral-vibe package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mistral-vibe
```

**Declared in:** [home-manager/modules/programs/mistral-vibe.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mistral-vibe.nix)

## `programs.mistral-vibe.settings`

Mistral Vibe configuration. For available settings see <https://github.com/mistralai/mistral-vibe>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  active_model = "devstral-latest";
  tool_paths = [];

  providers = [
    {
      name = "mistral";
      backend = "mistral";
      api_base = "https://api.mistral.ai/v1";
      api_key_env_var = "MISTRAL_API_KEY";
      api_style = "openai";
    }
  ];

  models = [
    {
      name = "devstral-latest";
      provider = "mistral";
      alias = "devstral-latest";
      temperature = 0.1;
      input_price = 0.4;
      output_price = 2.0;
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/mistral-vibe.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mistral-vibe.nix)
