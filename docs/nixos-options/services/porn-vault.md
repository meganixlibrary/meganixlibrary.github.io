---
title: "services.porn-vault"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.porn-vault"
license: "MIT"
options: 7
---

# services.porn-vault

## `services.porn-vault.enable`

Whether to enable Porn-Vault.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)

## `services.porn-vault.package`

The porn-vault package to use.

**Type:** `package`

**Default:**

```nix
pkgs.porn-vault
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)

## `services.porn-vault.autoStart`

Whether to start porn-vault automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)

## `services.porn-vault.cmdArgs`

Extra commandline args to pass to porn-vault.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"--generate-missing-image-thumbnails"
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)

## `services.porn-vault.openFirewall`

Whether to open the Porn-Vault port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)

## `services.porn-vault.port`

Which port Porn-Vault will use.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)

## `services.porn-vault.settings`

Configuration for Porn-Vault. The attributes are serialized to JSON in config.json.

See <https://gitlab.com/porn-vault/porn-vault/-/blob/dev/config.example.json>

**Type:** `JSON value`

**Default:**

```nix
{
  binaries = {
    ffmpeg = "ffmpeg";
    ffprobe = "ffprobe";
    imagemagick = {
      convert = "convert";
      identify = "identify";
      montage = "montage";
    };
  };
  diagnostics = {
    deadAudioChannelDetection = {
      volumeThreshold = -50;
    };
  };
  import = {
    images = [
      {
        enable = true;
        exclude = [ ];
        extensions = [
          ".jpg"
          ".jpeg"
          ".png"
          ".gif"
        ];
        include = [ ];
        path = "/media/porn-vault/images";
      }
    ];
    videos = [
      {
        enable = true;
        exclude = [ ];
        extensions = [
          ".mp4"
          ".mov"
          ".webm"
        ];
        include = [ ];
        path = "/media/porn-vault/videos";
      }
    ];
  };
  matching = {
    applyActorLabels = true;
    applyStudioLabels = true;
    ignoreSingleNames = true;
    regexAliasesCaseSensitive = false;
  };
  persistence = {
    libraryPath = "/media/porn-vault/lib/library";
    tempFolder = "tmp";
  };
  plugins = {
    events = {
      "scene:created" = [ ];
    };
    register = { };
  };
  processing = {
    bookmarkNewScenes = false;
    generatePreviewStrip = true;
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/porn-vault/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/porn-vault/default.nix)
