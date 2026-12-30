---
title: "services.system76-scheduler"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.system76-scheduler"
license: "MIT"
options: 45
---

# services.system76-scheduler

## `services.system76-scheduler.enable`

Whether to enable system76-scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.package`

Which System76-Scheduler package to use.

**Type:** `package`

**Default:**

```nix
pkgs.system76-scheduler
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments`

Process profile assignments.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nix-builds = {
    nice = 15;
    class = "batch";
    ioClass = "idle";
    matchers = [
      "nix-daemon"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments.<name>.class`

CPU scheduler class.

**Type:** `null or one of "idle", "batch", "other", "rr", "fifo"`

**Default:**

```nix
null
```

**Example:**

```nix
"batch"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments.<name>.ioClass`

IO scheduler class.

**Type:** `null or one of "idle", "best-effort", "realtime"`

**Default:**

```nix
null
```

**Example:**

```nix
"best-effort"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments.<name>.ioPrio`

IO scheduler priority.

**Type:** `null or integer between 0 and 7 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments.<name>.matchers`

Process matchers.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "include cgroup=\"/user.slice/*.service\" parent=\"systemd\""
  "emacs"
]
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments.<name>.nice`

Niceness.

**Type:** `null or integer between -20 and 19 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.assignments.<name>.prio`

CPU scheduler priority.

**Type:** `null or integer between 1 and 99 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
49
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.exceptions`

Processes that are left alone.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "include descends=\"schedtool\""
  "schedtool"
]
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.enable`

Tweak CFS latency parameters when going on/off battery

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.default.bandwidth-size`

`sched_cfs_bandwidth_slice_us`.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.default.latency`

`sched_latency_ns`.

**Type:** `signed integer`

**Default:**

```nix
6
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.default.nr-latency`

`sched_nr_latency`.

**Type:** `signed integer`

**Default:**

```nix
8
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.default.preempt`

Preemption mode.

**Type:** `one of "none", "voluntary", "full"`

**Default:**

```nix
"voluntary"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.default.wakeup-granularity`

`sched_wakeup_granularity_ns`.

**Type:** `floating point number`

**Default:**

```nix
1.0
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.responsive.bandwidth-size`

`sched_cfs_bandwidth_slice_us`.

**Type:** `signed integer`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.responsive.latency`

`sched_latency_ns`.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.responsive.nr-latency`

`sched_nr_latency`.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.responsive.preempt`

Preemption mode.

**Type:** `one of "none", "voluntary", "full"`

**Default:**

```nix
"full"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.cfsProfiles.responsive.wakeup-granularity`

`sched_wakeup_granularity_ns`.

**Type:** `floating point number`

**Default:**

```nix
0.5
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.enable`

Tweak scheduling of individual processes in real time.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.enable`

Boost foreground process priorities.

(And de-boost background ones). Note that this option needs cooperation from the desktop environment to work. On Gnome the client side is implemented by the "System76 Scheduler" shell extension.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.background.class`

CPU scheduler class.

**Type:** `null or one of "idle", "batch", "other", "rr", "fifo"`

**Default:**

```nix
null
```

**Example:**

```nix
"batch"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.background.ioClass`

IO scheduler class.

**Type:** `null or one of "idle", "best-effort", "realtime"`

**Default:**

```nix
"idle"
```

**Example:**

```nix
"best-effort"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.background.ioPrio`

IO scheduler priority.

**Type:** `null or integer between 0 and 7 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.background.matchers`

Process matchers.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "include cgroup=\"/user.slice/*.service\" parent=\"systemd\""
  "emacs"
]
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.background.nice`

Niceness.

**Type:** `null or integer between -20 and 19 (both inclusive)`

**Default:**

```nix
6
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.background.prio`

CPU scheduler priority.

**Type:** `null or integer between 1 and 99 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
49
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.foreground.class`

CPU scheduler class.

**Type:** `null or one of "idle", "batch", "other", "rr", "fifo"`

**Default:**

```nix
null
```

**Example:**

```nix
"batch"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.foreground.ioClass`

IO scheduler class.

**Type:** `null or one of "idle", "best-effort", "realtime"`

**Default:**

```nix
"best-effort"
```

**Example:**

```nix
"best-effort"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.foreground.ioPrio`

IO scheduler priority.

**Type:** `null or integer between 0 and 7 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.foreground.matchers`

Process matchers.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "include cgroup=\"/user.slice/*.service\" parent=\"systemd\""
  "emacs"
]
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.foreground.nice`

Niceness.

**Type:** `null or integer between -20 and 19 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.foregroundBoost.foreground.prio`

CPU scheduler priority.

**Type:** `null or integer between 1 and 99 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
49
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.enable`

Boost Pipewire client priorities.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.profile.class`

CPU scheduler class.

**Type:** `null or one of "idle", "batch", "other", "rr", "fifo"`

**Default:**

```nix
null
```

**Example:**

```nix
"batch"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.profile.ioClass`

IO scheduler class.

**Type:** `null or one of "idle", "best-effort", "realtime"`

**Default:**

```nix
"best-effort"
```

**Example:**

```nix
"best-effort"
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.profile.ioPrio`

IO scheduler priority.

**Type:** `null or integer between 0 and 7 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.profile.matchers`

Process matchers.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "include cgroup=\"/user.slice/*.service\" parent=\"systemd\""
  "emacs"
]
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.profile.nice`

Niceness.

**Type:** `null or integer between -20 and 19 (both inclusive)`

**Default:**

```nix
-6
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.pipewireBoost.profile.prio`

CPU scheduler priority.

**Type:** `null or integer between 1 and 99 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
49
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.refreshInterval`

Process list poll interval, in seconds

**Type:** `signed integer`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.settings.processScheduler.useExecsnoop`

Use execsnoop (otherwise poll the precess list periodically).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)

## `services.system76-scheduler.useStockConfig`

Use the (reasonable and featureful) stock configuration.

When this option is `true`, `services.system76-scheduler.settings` are ignored.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/system76-scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/system76-scheduler.nix)
