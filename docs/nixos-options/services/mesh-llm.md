---
title: "services.mesh-llm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mesh-llm"
license: "MIT"
options: 10
---

# services.mesh-llm

## `services.mesh-llm.enable`

Whether to enable a MeshLLM node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.package`

The mesh-llm package to use. The native runtime it bundles decides the GPU backend the node can use.

**Type:** `package`

**Default:**

```nix
pkgs.mesh-llm
```

**Example:**

```nix
pkgs.mesh-llm.override { skippy-native-runtime = pkgs.skippy-native-runtime.override { vulkanSupport = true; }; }
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.allowRuntimeDownloads`

Whether MeshLLM may download prebuilt native runtimes at startup when the package's runtime does not fit the host. Off, it uses only the runtime built by Nix and doesn't fetch its runtime catalog from GitHub. On, MeshLLM's own `runtime.native_runtime.download` setting decides, which defaults to downloading.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.environmentFiles`

Environment files for secrets, such as `HF_TOKEN` for gated models.

**Type:** `list of absolute path not in the Nix store`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/mesh-llm.env"
]
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.extraArgs`

Extra arguments for `mesh-llm serve`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--auto"
  "--publish"
]
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.joinTokenFile`

Invite token of a private mesh to join. The service reads it as a systemd credential, so the file can stay readable only by root. To change the token, replace the file and restart `mesh-llm.service`.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/mesh-llm-invite-token"
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.meshPort`

UDP port for the mesh's QUIC traffic between nodes. `null` lets MeshLLM pick a random port, which works behind NAT but can't be opened in a firewall.

**Type:** `null or integer between 1 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
7842
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.openFirewall`

Whether to open [`services.mesh-llm.meshPort`](#servicesmesh-llmmeshport) (UDP) for other nodes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.ownerKeyFile`

Owner keystore created with `mesh-llm auth init`. It attests that this node belongs to its owner, for meshes that admit only owned nodes (`--trust-policy` in [`services.mesh-llm.extraArgs`](#servicesmesh-llmextraargs)), and lets the console save configuration. The service reads it as a systemd credential and doesn't start if it can't load it. Put the passphrase of an encrypted keystore in `MESH_LLM_OWNER_PASSPHRASE` in [`services.mesh-llm.environmentFiles`](#servicesmesh-llmenvironmentfiles).

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/mesh-llm-owner-keystore.json"
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)

## `services.mesh-llm.settings`

MeshLLM configuration (`~/.mesh-llm/config.toml`), such as the models to serve. When set, it replaces the file at every start, so changes made in the console are lost. When empty, MeshLLM manages the file. It ends up in the Nix store; put secrets in [`services.mesh-llm.environmentFiles`](#servicesmesh-llmenvironmentfiles) instead.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  models = [
    {
      model = "Qwen3-8B-Q4_K_M";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/misc/mesh-llm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mesh-llm.nix)
