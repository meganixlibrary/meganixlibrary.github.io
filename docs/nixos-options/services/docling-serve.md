---
title: "services.docling-serve"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.docling-serve"
license: "MIT"
options: 8
---

# services.docling-serve

## `services.docling-serve.enable`

Whether to enable Docling Serve server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.package`

The docling-serve package to use.

**Type:** `package`

**Default:**

```nix
pkgs.docling-serve
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.environment`

Extra environment variables for Docling Serve. For more details see <https://github.com/docling-project/docling-serve/blob/main/docs/configuration.md>

**Type:** `attribute set of string`

**Default:**

```nix
{
  DOCLING_SERVE_ENABLE_UI = "False";
}
```

**Example:**

```nix
''
  {
    DOCLING_SERVE_ENABLE_UI = "True";
  }
''
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/doclingServeSecrets"
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.host`

The host address which the Docling Serve server HTTP interface listens to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.openFirewall`

Whether to open the firewall for Docling Serve. This adds `services.Docling Serve.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.port`

Which port the Docling Serve server listens to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5001
```

**Example:**

```nix
11111
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)

## `services.docling-serve.stateDir`

State directory of Docling Serve.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/docling-serve"
```

**Example:**

```nix
"/home/foo"
```

**Declared in:** [nixos/modules/services/misc/docling-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docling-serve.nix)
