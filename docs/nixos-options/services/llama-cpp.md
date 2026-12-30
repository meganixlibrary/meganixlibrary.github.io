---
title: "services.llama-cpp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.llama-cpp"
license: "MIT"
options: 6
---

# services.llama-cpp

## `services.llama-cpp.enable`

Whether to enable llama.cpp HTTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/llama-cpp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/llama-cpp.nix)

## `services.llama-cpp.package`

The llama-cpp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.llama-cpp
```

**Declared in:** [nixos/modules/services/misc/llama-cpp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/llama-cpp.nix)

## `services.llama-cpp.openFirewall`

Open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/llama-cpp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/llama-cpp.nix)

## `services.llama-cpp.settings`

Command-line arguments for `llama-server`.

See <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md> for the full list of options.

**Type:** `open submodule of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  batch-size = 512;
  ctx-size = 252144;
  flash-attn = "on";
  host = "0.0.0.0";
  model = "/mnt/llms/Foo3.6-27B-UD-Q4_K_XL.gguf";
  port = 1337;
  spec-draft-n-max = 2;
  spec-type = "draft-mtp";
  temp = 0.6;
  top-k = 20;
  top-p = 0.95;
  ubatch-size = 256;
}
```

**Declared in:** [nixos/modules/services/misc/llama-cpp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/llama-cpp.nix)

## `services.llama-cpp.settings.host`

IP address on which the server should listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/llama-cpp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/llama-cpp.nix)

## `services.llama-cpp.settings.port`

Port on which the server should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
1337
```

**Declared in:** [nixos/modules/services/misc/llama-cpp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/llama-cpp.nix)
