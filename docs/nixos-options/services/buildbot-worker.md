---
title: "services.buildbot-worker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.buildbot-worker"
license: "MIT"
options: 15
---

# services.buildbot-worker

## `services.buildbot-worker.enable`

Whether to enable the Buildbot Worker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.package`

The buildbot-worker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.buildbot-worker
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.packages`

Packages to add to PATH for the buildbot process.

**Type:** `list of package`

**Default:**

```nix
[ pkgs.git ]
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.adminMessage`

Name of the administrator of this worker

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.buildbotDir`

Specifies the Buildbot directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.buildbot-worker.home}/worker"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.extraGroups`

List of extra groups that the Buildbot Worker user should be a part of.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.group`

Primary group of buildbot Worker user.

**Type:** `string`

**Default:**

```nix
"bbworker"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.home`

Buildbot home directory.

**Type:** `absolute path`

**Default:**

```nix
"/home/bbworker"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.hostMessage`

Description of this worker

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.keepalive`

This is a number that indicates how frequently keepalive messages should be sent from the worker to the buildmaster, expressed in seconds.

**Type:** `signed integer`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.masterUrl`

Specifies the Buildbot Worker connection string.

**Type:** `string`

**Default:**

```nix
"localhost:9989"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.user`

User the buildbot Worker should execute under.

**Type:** `string`

**Default:**

```nix
"bbworker"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.workerPass`

Specifies the Buildbot Worker password.

**Type:** `string`

**Default:**

```nix
"pass"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.workerPassFile`

File used to store the Buildbot Worker password

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)

## `services.buildbot-worker.workerUser`

Specifies the Buildbot Worker user.

**Type:** `string`

**Default:**

```nix
"example-worker"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildbot/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildbot/worker.nix)
