---
title: "services.forgejo-runner"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.forgejo-runner"
license: "MIT"
options: 14
---

# services.forgejo-runner

## `services.forgejo-runner.package`

The forgejo-runner package to use.

**Type:** `package`

**Default:**

```nix
pkgs.forgejo-runner
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances`

Forgejo Runner instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.enable`

Whether to enable this Forgejo Runner instance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.hostPackages`

List of packages that are available to your workflow and actions when the runner is configured with a label of type `host` ([`services.forgejo-runner.instances.<name>.runtimes.host`](#servicesforgejo-runnerinstancesnameruntimeshost)).

> **Note:** `gitMinimal` is always part of the environment because `forgejo-runner` depends on it. If you need a different variant of `git`, e.g. `gitFull`, add it here. Your package will take priority over `gitMinimal`.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  bash
  coreutils
  curl
  gawk
  gnused
  nodejs
  wget
]
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.runtimes.docker`

Whether to configure the systemd service to work with Docker.

> **Warning:** Setting this will override the automatic detection and safeguards.

**Type:** `boolean`

**Default:**

Whether this instance has at least one label with infix `:docker`\
and `config.virtualisation.docker.enable` set to `true`.

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.runtimes.host`

Whether to configure the systemd service for jobs with the backend of type `host`.

> **Warning:** Setting this will override the automatic detection and safeguards.

**Type:** `boolean`

**Default:**

Whether this instance has at least one label with suffix `:host`.

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.runtimes.podman`

Whether to configure the systemd service to work with Podman.

> **Warning:** Setting this will override the automatic detection and safeguards.

**Type:** `boolean`

**Default:**

Whether this instance has at least one label with infix `:docker`\
and `config.virtualisation.podman.enable` set to `true`.

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.secrets`

This follows the same structure as [`services.forgejo-runner.instances.<name>.settings`](#servicesforgejo-runnerinstancesnamesettings) but the value of each key is a path.

The specified secret path is then read by systemd via [`LoadCredential=`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#Credentials) and templated into [`services.forgejo-runner.instances.<name>.settings`](#servicesforgejo-runnerinstancesnamesettings) for you.

**Type:** `nested attribute set of absolute path not in the Nix store`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server.connections.example = {
    token_url = "/run/keys/forgejo-runner_token";
  };

  cache = {
    secret_url = "/run/keys/forgejo-runner_cache-secret";
  };
}
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.settings`

Free-form settings written directly to the `config.yaml` file. Refer to [`config.example.yaml`](https://code.forgejo.org/forgejo/runner/src/branch/main/internal/pkg/config/config.example.yaml) or run `forgejo-runner generation-config` for supported values.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.settings.runner.labels`

Labels used to map jobs to their runtime environment.

Many common actions require `bash`, `git` and `node`, as well as a filesystem that follows the filesystem hierarchy standard.

If you specify a label of type `docker`, the resulting runner service will be automatically added to the *Podman* or *Docker* group.

See <https://forgejo.org/docs/latest/admin/actions/configuration/#choosing-labels>.

> **Note:** Labels of type [`lxc`](https://forgejo.org/docs/latest/admin/actions/configuration/#lxc) are currently not supported.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  # provide a debian base with nodejs for actions
  "debian-latest:docker://node:current"
  # fake the ubuntu name, because node provides no ubuntu builds
  "ubuntu-latest:docker://node:current"
  # provide native execution on the host
  #"native:host"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.settings.server.connections`

One or more connections to Forgejo instances, each with a UUID and Token pair.

See <https://forgejo.org/docs/latest/admin/actions/registration/>.

> **Note:** Ephemeral runner mode is not yet supported by this module.

**Type:** `attribute set of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default = {
    url = "https://example.com/";
    uuid = "c9e50be9-a7c3-4aee-ba35-624c4ff8c519";

    # Also see services.forgejo-runner.instances.<name>.secrets.server.connections.<name>.token_url
    token = "6634bb58be0db23cc013a2e72dd1828ae0257cf";
  };
}
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.settings.server.connections.<name>.token`

Token of this runner.

See <https://forgejo.org/docs/latest/admin/actions/registration/>.

> **Note:** The deprecated "Registration Token" is not supported. You need a UUID and Token pair.

> **Warning:** The value will be stored unencrypted in the world-readable Nix store. To store the secret securely, see `services.forgejo-runner.instances.<name>.secrets.server.connections.<name>.token_url`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"6634bb58be0db23cc013a2e72dd1828ae0257cf"
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.settings.server.connections.<name>.url`

Base URL of your Forgejo instance.

**Type:** `string`

**Example:**

```nix
"https://example.com/"
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)

## `services.forgejo-runner.instances.<name>.settings.server.connections.<name>.uuid`

UUID of this runner.

See <https://forgejo.org/docs/latest/admin/actions/registration/>.

**Type:** `string`

**Example:**

```nix
"c9e50be9-a7c3-4aee-ba35-624c4ff8c519"
```

**Declared in:** [nixos/modules/services/continuous-integration/forgejo-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/forgejo-runner.nix)
