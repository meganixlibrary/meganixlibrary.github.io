---
title: "services.llama-swap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.llama-swap"
license: "MIT"
options: 10
---

# services.llama-swap

## `services.llama-swap.enable`

Whether to enable the llama-swap service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.package`

The llama-swap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.llama-swap
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.listenAddress`

Address that llama-swap listens on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.openFirewall`

Whether to open the firewall for llama-swap. This adds `port` to [`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.port`

Port that llama-swap listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
11343
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.settings`

llama-swap configuration. Refer to the [llama-swap example configuration](https://github.com/mostlygeek/llama-swap/blob/main/docs/config.example.yaml) for details on supported values.

**Type:** `open submodule of (YAML 1.1 value)`

**Example:**

```nix
let
  llama-cpp = pkgs.llama-cpp.override { rocmSupport = true; };
  llama-server = lib.getExe' llama-cpp "llama-server";
in
{
  healthCheckTimeout = 60;
  models = {
    "some-model" = {
      cmd = "${llama-server} --port ${PORT} -m /var/lib/llama-cpp/models/some-model.gguf -ngl 0 --no-webui";
      aliases = [
        "the-best"
      ];
    };
    "other-model" = {
      proxy = "http://127.0.0.1:5555";
      cmd = "${llama-server} --port 5555 -m /var/lib/llama-cpp/models/other-model.gguf -ngl 0 -c 4096 -np 4 --no-webui";
      concurrencyLimit = 4;
    };
  };
};
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.tls.enable`

Whether to enable TLS encryption.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.tls.certFile`

Path to the TLS certificate file. This certificate will be offered to, and may be verified by, clients.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/cert.pem"
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.tls.keyFile`

Path to the TLS private key file. This key will be used to decrypt, data received from clients.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/key.pem"
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)

## `services.llama-swap.validateConfigFile`

Whether to enable validating configuration with `llama-swap -validate`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/llama-swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/llama-swap.nix)
