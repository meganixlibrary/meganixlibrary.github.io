---
title: "services.birdwatcher"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.birdwatcher"
license: "MIT"
options: 4
---

# services.birdwatcher

## `services.birdwatcher.enable`

Whether to enable Birdwatcher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/birdwatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/birdwatcher.nix)

## `services.birdwatcher.package`

The birdwatcher package to use.

**Type:** `package`

**Default:**

```nix
pkgs.birdwatcher
```

**Declared in:** [nixos/modules/services/networking/birdwatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/birdwatcher.nix)

## `services.birdwatcher.flags`

Flags to append to the program call

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-worker-pool-size 16"
  "-6"
]
```

**Declared in:** [nixos/modules/services/networking/birdwatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/birdwatcher.nix)

## `services.birdwatcher.settings`

birdwatcher configuration, for configuration options see the example on [github](https://github.com/alice-lg/birdwatcher/blob/master/etc/birdwatcher/birdwatcher.conf)

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
[server]
allow_from = []
allow_uncached = false
modules_enabled = ["status",
                   "protocols",
                   "protocols_bgp",
                   "protocols_short",
                   "routes_protocol",
                   "routes_peer",
                   "routes_table",
                   "routes_table_filtered",
                   "routes_table_peer",
                   "routes_filtered",
                   "routes_prefixed",
                   "routes_noexport",
                   "routes_pipe_filtered_count",
                   "routes_pipe_filtered"
                  ]

[status]
reconfig_timestamp_source = "bird"
reconfig_timestamp_match = "# created: (.*)"

filter_fields = []

[bird]
listen = "0.0.0.0:29184"
config = "/etc/bird/bird.conf"
birdc  = "${pkgs.bird2}/bin/birdc"
ttl = 5 # time to live (in minutes) for caching of cli output

[parser]
filter_fields = []

[cache]
use_redis = false # if not using redis cache, activate housekeeping to save memory!

[housekeeping]
interval = 5
force_release_memory = true
```

**Declared in:** [nixos/modules/services/networking/birdwatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/birdwatcher.nix)
