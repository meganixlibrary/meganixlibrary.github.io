---
title: "services.ollama"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ollama"
license: "MIT"
options: 13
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

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.package`

The ollama package to use. Different packages use different hardware acceleration.

- `ollama`: default behavior; usually equivalent to `ollama-cpu`
  - if `nixpkgs.config.rocmSupport` is enabled, is equivalent to `ollama-rocm`
  - if `nixpkgs.config.cudaSupport` is enabled, is equivalent to `ollama-cuda`
  - otherwise defaults to `ollama-cpu`
- `ollama-cpu`: disable GPU; only use CPU
- `ollama-rocm`: supported by most modern AMD GPUs
  - may require overriding gpu type with `services.ollama.rocmOverrideGfx` if rocm doesn't detect your AMD gpu
- `ollama-cuda`: supported by most modern NVIDIA GPUs
- `ollama-vulkan`: supported by most GPUs

**Type:** `package`

**Default:**

```nix
pkgs.ollama
```

**Example:**

```nix
pkgs.ollama-rocm
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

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

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.group`

Group under which to run ollama. Only used when `services.ollama.user` is set.

The group will automatically be created, if this option is set to a non-null value.

**Type:** `null or string`

**Default:**

```nix
config.services.ollama.user
```

**Example:**

```nix
"ollama"
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.home`

The home directory that the ollama service is started in.

**Type:** `string`

**Default:**

```nix
"/var/lib/ollama"
```

**Example:**

```nix
"/home/foo"
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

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

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.loadModels`

Download these models using `ollama pull` as soon as `ollama.service` has started.

This creates a systemd unit `ollama-model-loader.service`. Use `services.ollama.syncModels` to automatically remove any models not currently declared here.

Search for models of your choice from: <https://ollama.com/library>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "dolphin3"
  "gemma3"
  "gemma3:27b"
  "deepseek-r1:latest"
  "deepseek-r1:1.5b"
]
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.modelsDir`

The directory that the ollama service will read models from and download new models to.

**Type:** `string`

**Default:**

```nix
"\${config.services.ollama.home}/models"
```

**Example:**

```nix
"/path/to/ollama/models"
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.openFirewall`

Whether to open the firewall for ollama.

This adds `services.ollama.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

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

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.rocmOverrideGfx`

Override what rocm will detect your gpu model as. For example, if you have an RX 5700 XT, try setting this to `"10.1.0"` (gfx 1010).

This sets the value of `HSA_OVERRIDE_GFX_VERSION`. See [ollama's docs](https://github.com/ollama/ollama/blob/main/docs/gpu.md#amd-radeon) for details.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10.3.0"
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.syncModels`

Synchronize all currently installed models with those declared in `services.ollama.loadModels`, removing any models that are installed but not currently declared there.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)

## `services.ollama.user`

User account under which to run ollama. Defaults to [`DynamicUser`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#DynamicUser=) when set to `null`.

The user will automatically be created, if this option is set to a non-null value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ollama"
```

**Declared in:** [nixos/modules/services/misc/ollama.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollama.nix)
