---
title: "hardware.block"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.block"
license: "MIT"
options: 4
---

# hardware.block

## `hardware.block.defaultScheduler`

Default block I/O scheduler.

Unless `null`, the value is assigned through a udev rule matching all block devices.

**Type:** `null or udev rule value`

**Default:**

```nix
null
```

**Example:**

```nix
"kyber"
```

**Declared in:** [nixos/modules/hardware/iosched.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/iosched.nix)

## `hardware.block.defaultSchedulerExclude`

Device name pattern to exclude from default scheduler assignment through `config.hardware.block.defaultScheduler` and `config.hardware.block.defaultSchedulerRotational`.

By default this excludes loop devices which generally do not benefit from extra I/O scheduling in addition to the scheduling already performed for their backing devices.

This setting does not affect `config.hardware.block.scheduler`.

**Type:** `null or udev rule value`

**Default:**

```nix
"loop[0-9]*"
```

**Declared in:** [nixos/modules/hardware/iosched.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/iosched.nix)

## `hardware.block.defaultSchedulerRotational`

Default block I/O scheduler for rotational drives (e.g. hard disks).

Unless `null`, the value is assigned through a udev rule matching all rotational block devices.

This option takes precedence over `config.hardware.block.defaultScheduler`.

**Type:** `null or udev rule value`

**Default:**

```nix
null
```

**Example:**

```nix
"bfq"
```

**Declared in:** [nixos/modules/hardware/iosched.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/iosched.nix)

## `hardware.block.scheduler`

Assign block I/O scheduler by device name pattern.

Names are matched using the [`udev(7)`](https://www.freedesktop.org/software/systemd/man/udev.html) pattern syntax:

- `*`

  Matches zero or more characters.

- `?`

  Matches any single character.

- `[]`

  Matches any single character specified in the brackets. Ranges are supported via the `-` character.

- `|`

  Separates alternative patterns.

Please note that overlapping patterns may produce unexpected results. More complex configurations requiring these should instead be specified directly through custom udev rules, for example via [`config.services.udev.extraRules`](../services/udev.md#servicesudevextrarules), to ensure correct ordering.

Available schedulers depend on the kernel configuration but modern Linux systems typically support:

- `none`

  No‐operation scheduler with no re‐ordering of requests. Suitable for devices with fast random I/O such as NVMe SSDs.

- [`mq-deadline`](https://www.kernel.org/doc/html/latest/block/deadline-iosched.html)

  Simple latency‐oriented general‐purpose scheduler.

- [`kyber`](https://www.kernel.org/doc/html/latest/block/kyber-iosched.html)

  Simple latency‐oriented scheduler for fast multi‐queue devices like NVMe SSDs.

- [`bfq`](https://www.kernel.org/doc/html/latest/block/bfq-iosched.html)

  Complex fairness‐oriented scheduler. Higher processing overhead, but good interactive response, especially with slower devices.

Schedulers assigned through this option take precedence over `config.hardware.block.defaultScheduler` and `config.hardware.block.defaultSchedulerRotational` but may be overridden by other udev rules.

**Type:** `attribute set of udev rule value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "mmcblk[0-9]*" = "bfq";
  "nvme[0-9]*" = "kyber";
}
```

**Declared in:** [nixos/modules/hardware/iosched.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/iosched.nix)
