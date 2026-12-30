---
title: "services.shairport-sync"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shairport-sync"
license: "MIT"
options: 7
---

# services.shairport-sync

## `services.shairport-sync.enable`

Enable the shairport-sync daemon.

Running with a local system-wide or remote pulseaudio server is recommended.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)

## `services.shairport-sync.package`

The shairport-sync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shairport-sync
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)

## `services.shairport-sync.arguments`

Arguments to pass to the daemon. Defaults to a local pulseaudio server.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)

## `services.shairport-sync.group`

Group account name under which to run shairport-sync. The account will be created.

**Type:** `string`

**Default:**

```nix
"shairport"
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)

## `services.shairport-sync.openFirewall`

Whether to automatically open ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)

## `services.shairport-sync.settings`

Configuration options for Shairport-Sync.

See the example [shairport-sync.conf](https://github.com/mikebrady/shairport-sync/blob/master/scripts/shairport-sync.conf) for possible options.

**Type:** `attribute set of (libconfig value)`

**Default:**

```nix
{
  diagnostics = {
    log_verbosity = 1;
  };
  general = {
    output_backend = "pulseaudio";
  };
}
```

**Example:**

```nix
{
  general = {
    name = "NixOS Shairport";
    output_backend = "pipewire";
  };
  metadata = {
    cover_art_cache_directory = "/tmp/shairport-sync/.cache/coverart";
    enabled = "yes";
    include_cover_art = "yes";
    pipe_name = "/tmp/shairport-sync-metadata";
    pipe_timeout = 5000;
  };
  mqtt = {
    enabled = "yes";
    hostname = "mqtt.server.domain.example";
    port = 1883;
    publish_cover = "yes";
    publish_parsed = "yes";
  };
}
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)

## `services.shairport-sync.user`

User account name under which to run shairport-sync. The account will be created.

**Type:** `string`

**Default:**

```nix
"shairport"
```

**Declared in:** [nixos/modules/services/networking/shairport-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shairport-sync.nix)
