---
title: "services.liquidsoap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.liquidsoap"
license: "MIT"
options: 1
---

# services.liquidsoap

## `services.liquidsoap.streams`

Set of Liquidsoap streams to start, one systemd service per stream.

**Type:** `attribute set of (absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myStream1 = "/etc/liquidsoap/myStream1.liq";
  myStream2 = ./myStream2.liq;
  myStream3 = "out(playlist(\"/srv/music/\"))";
}
```

**Declared in:** [nixos/modules/services/audio/liquidsoap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/liquidsoap.nix)
