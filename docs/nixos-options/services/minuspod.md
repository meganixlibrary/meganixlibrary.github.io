---
title: "services.minuspod"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.minuspod"
license: "MIT"
options: 11
---

# services.minuspod

## `services.minuspod.enable`

Whether to enable MinusPod, self-hosted podcast ad-removal server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.package`

The minuspod package to use.

**Type:** `package`

**Default:**

```nix
pkgs.minuspod
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.baseUrl`

Public URL for generated feed links (`BASE_URL`). Should match the externally reachable address.

**Type:** `string`

**Default:**

```nix
"http://localhost:8000"
```

**Example:**

```nix
"https://podcasts.example.com"
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.dataDir`

Path to MinusPod data (SQLite DB, downloads, cache) inside of /var/lib.

**Type:** `string`

**Default:**

```nix
"minuspod"
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.environment`

Extra environment variables for MinusPod. Secrets should use `environmentFile`. See <https://github.com/ttlequals0/MinusPod/blob/main/docs/environment-variables.md> and `.env.example` for all options (`LLM_PROVIDER`, `ANTHROPIC_API_KEY`, `OPENROUTER_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_MODEL`, `WHISPER_MODEL`, `WHISPER_BACKEND`, ...).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LLM_PROVIDER = "ollama";
  OPENAI_BASE_URL = "http://127.0.0.1:11434/v1";
  OPENAI_MODEL = "qwen3:14b";
  WHISPER_API_BASE_URL = "https://api.groq.com/openai/v1";
  WHISPER_BACKEND = "openai-api";
}
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.environmentFile`

Environment file with secrets (e.g. `ANTHROPIC_API_KEY`, `OPENROUTER_API_KEY`, `MINUSPOD_MASTER_PASSPHRASE`, `MINUSPOD_SETUP_TOKEN`), passed to systemd via `EnvironmentFile`. Useful to prevent secrets from being world-readable in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/minuspod.env"
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.group`

Group under which MinusPod runs.

**Type:** `string`

**Default:**

```nix
"minuspod"
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.host`

Host address which MinusPod listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.openFirewall`

Open ports in the firewall for the MinusPod web interface and feeds.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.port`

TCP port MinusPod listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)

## `services.minuspod.user`

User account under which MinusPod runs.

**Type:** `string`

**Default:**

```nix
"minuspod"
```

**Declared in:** [nixos/modules/services/misc/minuspod.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/minuspod.nix)
