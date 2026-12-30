---
title: "services.ollama"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/ollama.html"
license: "MIT"
options: 6
---

# services.ollama

## `services.ollama.enable`

Whether to enable ollama server for local large language models.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/ollama.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ollama.nix)

## `services.ollama.package`

The ollama package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ollama
```

**Declared in:** [home-manager/modules/services/ollama.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ollama.nix)

## `services.ollama.acceleration`

What interface to use for hardware acceleration.

- `null`: default behavior
  - if `nixpkgs.config.rocmSupport` is enabled, uses `"rocm"`
  - if `nixpkgs.config.cudaSupport` is enabled, uses `"cuda"`
  - otherwise defaults to `false`
- `false`: disable GPU, only use CPU
- `"rocm"`: supported by most modern AMD GPUs
  - may require overriding gpu type with `services.ollama.rocmOverrideGfx` if rocm doesn't detect your AMD gpu
- `"cuda"`: supported by most modern NVIDIA GPUs
- `"vulkan"`: supported by most GPUs

**Type:** `null or one of false, "rocm", "cuda", "vulkan"`

**Default:**

```nix
null
```

**Example:**

```nix
"rocm"
```

**Declared in:** [home-manager/modules/services/ollama.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ollama.nix)

## `services.ollama.environmentVariables`

Set arbitrary environment variables for the ollama service.

Be aware that these are only seen by the ollama server (systemd service), not normal invocations like `ollama run`. Since `ollama run` is mostly a shell around the ollama server, this is usually sufficient.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HIP_VISIBLE_DEVICES = "0,1";
  OLLAMA_LLM_LIBRARY = "cpu";
}
```

**Declared in:** [home-manager/modules/services/ollama.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ollama.nix)

## `services.ollama.host`

The host address which the ollama server HTTP interface listens to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"[::]"
```

**Declared in:** [home-manager/modules/services/ollama.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ollama.nix)

## `services.ollama.port`

Which port the ollama server listens to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
11434
```

**Example:**

```nix
11111
```

**Declared in:** [home-manager/modules/services/ollama.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ollama.nix)
