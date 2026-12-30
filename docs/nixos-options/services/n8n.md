---
title: "services.n8n"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.n8n"
license: "MIT"
options: 24
---

# services.n8n

## `services.n8n.enable`

Whether to enable n8n server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.package`

The n8n package to use.

**Type:** `package`

**Default:**

```nix
pkgs.n8n
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.customNodes`

List of custom n8n community node packages to load. Each package is expected to be an npm package with an `n8n.nodes` entry in its `package.json`. The packages are made available to n8n via the `N8N_CUSTOM_EXTENSIONS` environment variable.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.n8n-nodes-carbonejs ]
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment`

Environment variables to pass to the n8n service. See <https://docs.n8n.io/hosting/configuration/environment-variables/> for available options.

Environment variables ending with `_FILE` are automatically handled as secrets: they are loaded via systemd credentials for secure access with `DynamicUser=true`.

This can be useful to pass secrets via tools like `agenix` or `sops-nix`.

**Type:** `open submodule of attribute set of (string or (string or signed integer convertible to it) or (string or boolean convertible to it))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  N8N_ENCRYPTION_KEY_FILE = "/run/n8n/encryption_key";
  DB_POSTGRESDB_PASSWORD_FILE = "/run/n8n/db_postgresdb_password";
  WEBHOOK_URL = "https://n8n.example.com";
}
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.GENERIC_TIMEZONE`

The n8n instance timezone. Important for schedule nodes (such as Cron).

**Type:** `null or string`

**Default:**

```nix
config.time.timeZone
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_DIAGNOSTICS_ENABLED`

Whether to share selected, anonymous telemetry with n8n. Note that if you set this to false, you can't enable Ask AI in the Code node.

**Type:** `string or boolean convertible to it`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_PORT`

The HTTP port n8n runs on.

**Type:** `string or 16 bit unsigned integer; between 0 and 65535 (both inclusive) convertible to it`

**Default:**

```nix
5678
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_RUNNERS_AUTH_TOKEN_FILE`

Path to a file containing the shared authentication token used between the n8n server (task broker) and the task runners.

This option is required when [`services.n8n.taskRunners.enable`](#servicesn8ntaskrunnersenable) is true. The file should be readable by the service and not stored in the Nix store. Use tools like `agenix` or `sops-nix` to manage this secret.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_RUNNERS_BROKER_LISTEN_ADDRESS`

Address the task broker listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_RUNNERS_BROKER_PORT`

Port the task broker listens on for task runner connections.

**Type:** `string or 16 bit unsigned integer; between 0 and 65535 (both inclusive) convertible to it`

**Default:**

```nix
5679
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_USER_FOLDER`

Provide the path where n8n will create the .n8n folder. This directory stores user-specific data, such as database file and encryption key.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/n8n"
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.environment.N8N_VERSION_NOTIFICATIONS_ENABLED`

When enabled, n8n sends notifications of new versions and security updates.

**Type:** `string or boolean convertible to it`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.openFirewall`

Open ports in the firewall for the n8n web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.enable`

Whether to enable n8n task runners for sandboxed Code node execution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.environment`

Environment variables for the task runner launcher and runners. These are common to all runners and passed via `allowed-env` in the launcher config. See <https://docs.n8n.io/hosting/configuration/environment-variables/task-runners/> for available options.

Environment variables ending with `_FILE` are automatically handled as secrets: they are loaded via systemd credentials for secure access with `DynamicUser=true`.

Note: The authentication token should be set via [`services.n8n.environment.N8N_RUNNERS_AUTH_TOKEN_FILE`](#servicesn8nenvironmentn8n_runners_auth_token_file).

**Type:** `open submodule of attribute set of (string or (string or signed integer convertible to it) or (string or boolean convertible to it))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  N8N_RUNNERS_AUTO_SHUTDOWN_TIMEOUT = 15;
  N8N_RUNNERS_MAX_CONCURRENCY = 10;
}
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.environment.N8N_RUNNERS_AUTH_TOKEN_FILE`

Path to the authentication token file for the task runner.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.n8n.environment.N8N_RUNNERS_AUTH_TOKEN_FILE
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.environment.N8N_RUNNERS_TASK_BROKER_URI`

URI of the n8n task broker that the runner connects to.

**Type:** `string`

**Default:**

```nix
"http://${config.services.n8n.environment.N8N_RUNNERS_BROKER_LISTEN_ADDRESS}:${config.services.n8n.environment.N8N_RUNNERS_BROKER_PORT}"
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.launcherPackage`

The n8n-task-runner-launcher package to use.

**Type:** `package`

**Default:**

```nix
pkgs.n8n-task-runner-launcher
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.runners`

Configuration for individual task runners.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  javascript = {
    enable = true;
    command = lib.getExe' config.services.n8n.package "n8n-task-runner";
    healthCheckPort = 5681;
  };
  python = {
    enable = true;
    command = lib.getExe' config.services.n8n.package "n8n-task-runner-python";
    healthCheckPort = 5682;
  };
}
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.runners.<name>.enable`

Whether to enable the ‹name› task runner. Only takes effect when [`services.n8n.taskRunners.enable`](#servicesn8ntaskrunnersenable) is true.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.runners.<name>.args`

Additional command-line arguments to pass to the task runner.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.runners.<name>.command`

Command to execute for this runner.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.runners.<name>.environment`

Environment variables specific to this task runner.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)

## `services.n8n.taskRunners.runners.<name>.healthCheckPort`

Port for the runner's health check server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/misc/n8n.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/n8n.nix)
