---
title: "services.lifecycled"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lifecycled"
license: "MIT"
options: 13
---

# services.lifecycled

## `services.lifecycled.enable`

Whether to enable lifecycled, a daemon for responding to AWS AutoScaling Lifecycle Hooks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.awsRegion`

The region used for accessing AWS services.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.cloudwatchGroup`

Write logs to a specific Cloudwatch Logs group.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.cloudwatchStream`

Write logs to a specific Cloudwatch Logs stream. Defaults to the instance ID.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.debug`

Enable debugging information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.handler`

The script to invoke to handle events.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.instanceId`

The instance ID to listen for events for.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.json`

Enable JSON logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.noSpot`

Disable the spot termination listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.queueCleaner.enable`

Whether to enable lifecycled-queue-cleaner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.queueCleaner.frequency`

How often to trigger the queue cleaner.

NOTE: This string should be a valid value for a systemd timer's `OnCalendar` configuration. See [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html) for more information.

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.queueCleaner.parallel`

The number of parallel deletes to run.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)

## `services.lifecycled.snsTopic`

The SNS topic that receives events.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/lifecycled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/lifecycled.nix)
