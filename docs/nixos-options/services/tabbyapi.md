---
title: "services.tabbyapi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tabbyapi"
license: "MIT"
options: 14
---

# services.tabbyapi

## `services.tabbyapi.enable`

Whether to enable tabbyapi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.package`

The tabbyapi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tabbyapi
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.openFirewall`

Whether to open the firewall for the TabbyAPI port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings`

Configuration for TabbyAPI. See https://github.com/theroyallab/tabbyAPI/wiki/02.-Server-options and https://github.com/theroyallab/tabbyAPI/blob/main/config_sample.yml

**Type:** `open submodule of (YAML 1.1 value)`

**Example:**

```nix
{
  model = {
    model_name = "Qwen3_5-9B";
    max_seq_len = 32768;
    cache_mode = "8,8";
    tensor_parallel = true;
    gpu_split = [ 16 24 ];
  };
  draft_model.draft_mode = "ngram";
  memory.sysmem_kv_cache = 4096;
}
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.draft_model.draft_model_dir`

Directory to look for draft models Relative to the state directory.

**Type:** `string`

**Default:**

```nix
"models"
```

**Example:**

```nix
"drafts"
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.draft_model.draft_model_name`

An initial draft model to load. Ensure the model is in the model directory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Qwen3-0.6B-exl3"
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.lora.lora_dir`

Directory to look for LoRAs. Relative to the state directory.

**Type:** `string`

**Default:**

```nix
"loras"
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.model.cache_mode`

Enable different cache modes for VRAM savings. Specify the pair k_bits,v_bits where k_bits and v_bits are integers from 2-8. The legacy values 'FP16', 'Q8', 'Q6', 'Q4' are also accepted.

**Type:** `string`

**Default:**

```nix
"FP16"
```

**Example:**

```nix
"8,8"
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.model.max_seq_len`

Max sequence length (default: 4096). Set to -1 to fetch from the model's config.json

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
32768
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.model.model_dir`

Directory to look for models. Relative to the state directory.

**Type:** `string`

**Default:**

```nix
"models"
```

**Example:**

```nix
(pkgs.linkFarm "models" {
  qwen-8b = pkgs.fetchgit {
    url = "https://huggingface.co/turboderp/Qwen3-VL-8B-Instruct-exl3";
    rev = "652ab6be95b3e2880e78d87269013d98ca9c392d"; # 4bpw
    fetchLFS = true;
    hash = "sha256-n+9Mt7EZ3XHM0w8oGUZr4EBz91EFyp1VBpvl9Php/QM=";
  };
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.model.model_name`

An initial model to load. Make sure the model is located in the model directory! REQUIRED: This must be filled out to load a model on startup.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Qwen3_5-9B"
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.network.disable_auth`

Disable HTTP token authentication with requests. WARNING: This will make your instance vulnerable! Only turn this on if nothing but trusted local clients can reach the API. Note that web pages open in a browser on this machine also count as local callers; restrict `network.allowed_origins` if you disable auth.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.network.host`

The IP to host on. Use 0.0.0.0 to expose on all network adapters.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)

## `services.tabbyapi.settings.network.port`

The port to host on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/tabbyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tabbyapi.nix)
