---
title: "programs.aiac"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aiac.html"
license: "MIT"
options: 3
---

# programs.aiac

## `programs.aiac.enable`

Whether to enable aiac.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aiac.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aiac.nix)

## `programs.aiac.package`

The aiac package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aiac
```

**Declared in:** [home-manager/modules/programs/aiac.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aiac.nix)

## `programs.aiac.settings`

Configuration settings for aiac. All the available options can be found here: <https://github.com/gofireflyio/aiac/?tab=readme-ov-file#configuration>.

These settings are written to the world-readable Nix store, so avoid putting a literal API key here. aiac expands environment variables in `api_key`, so you can reference one instead, as in the example.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  backends = {
    localhost = {
      type = "ollama";
      url = "http://localhost:11434/api";
    };
    official_openai = {
      api_key = "$OPENAI_API_KEY";
      default_model = "gpt-4o";
      type = "openai";
    };
  };
  default_backend = "official_openai";
}
```

**Declared in:** [home-manager/modules/programs/aiac.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aiac.nix)
