---
title: "services.gitea-actions-runner"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gitea-actions-runner"
license: "MIT"
options: 11
---

# services.gitea-actions-runner

## `services.gitea-actions-runner.package`

The gitea-actions-runner package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitea-actions-runner
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances`

Gitea Actions Runner instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.enable`

Whether to enable Gitea Actions Runner instance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.hostPackages`

List of packages, that are available to actions, when the runner is configured with a host execution label.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  bash
  coreutils
  curl
  gawk
  gitMinimal
  gnused
  nodejs
  wget
]
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.labels`

Labels used to map jobs to their runtime environment. Changing these labels currently requires a new registration token.

Many common actions require bash, git and nodejs, as well as a filesystem that follows the filesystem hierarchy standard.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  # provide a debian base with nodejs for actions
  "debian-latest:docker://node:18-bullseye"
  # fake the ubuntu name, because node provides no ubuntu builds
  "ubuntu-latest:docker://node:18-bullseye"
  # provide native execution on the host
  #"native:host"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.name`

The name identifying the runner instance towards the Gitea/Forgejo instance.

**Type:** `string`

**Example:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.settings`

Configuration for gitea-runner daemon. See <https://gitea.com/gitea/runner/src/branch/main/internal/pkg/config/config.example.yaml> for an example configuration

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.settings.cache.external_secret_file`

Path to a file containing the shared secret for an external cache server.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.token`

Plain token to register at the configured Gitea/Forgejo instance.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.tokenFile`

Path to a file containing a token to register at the configured Gitea/Forgejo instance.

For backwards compatibility, the file may instead be a systemd-style environment file containing a `TOKEN` assignment, but this format is deprecated: a warning is emitted at runtime, and support will be removed in the future.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)

## `services.gitea-actions-runner.instances.<name>.url`

Base URL of your Gitea/Forgejo instance.

**Type:** `string`

**Example:**

```nix
"https://forge.example.com"
```

**Declared in:** [nixos/modules/services/continuous-integration/gitea-actions-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gitea-actions-runner.nix)
