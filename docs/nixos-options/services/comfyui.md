---
title: "services.comfyui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.comfyui"
license: "MIT"
options: 12
---

# services.comfyui

## `services.comfyui.enable`

Whether to enable ComfyUI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.package`

The comfyui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.comfyui
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.dataDir`

Directory holding ComfyUI's state: models, custom nodes, inputs, outputs and the database.

Defaults to the unit's `StateDirectory`. Any other directory is created with systemd-tmpfiles and bind-mounted into the service.

Existing state is not migrated, you need to move it yourself.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/comfyui"
```

**Example:**

```nix
"/srv/comfyui"
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.extraArgs`

Extra arguments to pass to the server. See `comfyui --help` for available args.

Flags set by the module are prepended with `lib.mkBefore`, so any user supplied flag wins over that.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--enable-assets"
  "--preview-method=auto"
]
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.extraPackages`

List of packages to add to ComfyUI's Python environment.

A popular example is `python3Packages.comfyui-manager` for installing and managing custom nodes from within ComfyUI.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
ps: with ps; [ ]
```

**Example:**

```nix
ps: with ps; [ comfyui-manager ]
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.listen`

The host addresses on which ComfyUI should listen.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Example:**

```nix
[
  "0.0.0.0"
  "::"
]
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.models`

ComfyUI models to fetch and symlink into `${services.comfyui.dataDir}/models/<installPath>/<name>`. Files placed manually in the `models` directory are left untouched.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ {
  name = "RealESRGAN_x4plus_anime_6B.pth";
  url = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth";
  hash = "sha256-+HLYN9PJDtLgUie+1xGvVnGm/RyffX6RyRGmHxVemdo=";
  installPaths = "upscale_models";
} ]
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.models.*.hash`

The SRI hash of the model file. Generate it with `nix-prefetch-url <url>`, or set this to `lib.fakeHash`, build once and copy the hash from the error message.

**Type:** `string`

**Example:**

```nix
"sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA="
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.models.*.installPaths`

String or list of target subdirectory names below `models/`, such as `upscale_models`, `loras`, `checkpoints`. Write bare directory names (the module assembles them into `models/<installPath>`, one symlink per install path); a single string is also accepted and upgraded to a one-element list.

**Type:** `(non-empty (list of string matching the pattern [A-Za-z0-9_-]+)) or string matching the pattern [A-Za-z0-9_-]+ convertible to it`

**Example:**

```nix
[
  "upscale_models"
]
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.models.*.name`

The model file name, used as the link name in `models/<installPath>/<name>`. It must be unique within the same `<installPath>`, to avoid conflicts.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.models.*.url`

The download URL of the model file. Pinned-resolve URLs (e.g. HuggingFace's `/resolve/<commit>/<file>`) are recommended to have a stable hash.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)

## `services.comfyui.port`

The port on that ComfyUI will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8188
```

**Example:**

```nix
1234
```

**Declared in:** [nixos/modules/services/misc/comfyui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/comfyui.nix)
