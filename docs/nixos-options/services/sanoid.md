---
title: "services.sanoid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sanoid"
license: "MIT"
options: 36
---

# services.sanoid

## `services.sanoid.enable`

Whether to enable Sanoid ZFS snapshotting service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.package`

The sanoid package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sanoid
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets`

Datasets to snapshot.

**Type:** `attribute set of (open submodule of dataset/template options)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.autoprune`

Whether to automatically prune old snapshots.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.autosnap`

Whether to automatically take snapshots.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.daily`

Number of daily snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.force_post_snapshot_script`

Whether to run the post script if the pre script fails

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.hourly`

Number of hourly snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.monthly`

Number of monthly snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.no_inconsistent_snapshot`

Whether to take a snapshot if the pre script fails

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.post_snapshot_script`

Script to run after taking snapshot.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.pre_snapshot_script`

Script to run before taking snapshot.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.processChildrenOnly`

Whether to only snapshot child datasets if recursing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.process_children_only`

Whether to only snapshot child datasets if recursing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.pruning_script`

Script to run after pruning snapshot.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.recursive`

Whether to recursively snapshot dataset children. You can also set this to `"zfs"` to handle datasets recursively in an atomic way without the possibility to override settings for child datasets.

**Type:** `boolean or value "zfs" (singular enum)`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.script_timeout`

Time limit for pre/post/pruning script execution time (\<=0 for infinite).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.useTemplate`

Names of the templates to use for this dataset.

**Type:** `list of configured template name`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.use_template`

Names of the templates to use for this dataset.

**Type:** `list of configured template name`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.datasets.<name>.yearly`

Number of yearly snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.extraArgs`

Extra arguments to pass to sanoid. See <https://github.com/jimsalterjrs/sanoid/#sanoid-command-line-options> for allowed options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
  "--readonly"
  "--debug"
]
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.interval`

Run sanoid at this interval. The default is to run hourly.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Example:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.settings`

Free-form settings written directly to the config file. See <https://github.com/jimsalterjrs/sanoid/blob/master/sanoid.defaults.conf> for allowed values.

**Type:** `attribute set of dataset/template options`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates`

Templates for datasets.

**Type:** `attribute set of (open submodule of dataset/template options)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.autoprune`

Whether to automatically prune old snapshots.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.autosnap`

Whether to automatically take snapshots.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.daily`

Number of daily snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.force_post_snapshot_script`

Whether to run the post script if the pre script fails

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.hourly`

Number of hourly snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.monthly`

Number of monthly snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.no_inconsistent_snapshot`

Whether to take a snapshot if the pre script fails

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.post_snapshot_script`

Script to run after taking snapshot.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.pre_snapshot_script`

Script to run before taking snapshot.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.pruning_script`

Script to run after pruning snapshot.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.script_timeout`

Time limit for pre/post/pruning script execution time (\<=0 for infinite).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)

## `services.sanoid.templates.<name>.yearly`

Number of yearly snapshots.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/sanoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/sanoid.nix)
