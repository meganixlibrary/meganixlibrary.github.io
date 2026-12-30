---
title: "services.gradient"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gradient"
license: "MIT"
options: 32
---

# services.gradient

## `services.gradient.enable`

Whether to enable Gradient, a Nix-CI for Teams.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.packages.frontend`

The gradient-frontend package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gradient-frontend
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.packages.server`

The gradient package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gradient
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.domain`

Domain under which Gradient is reachable.

**Type:** `string`

**Example:**

```nix
"gradient.example.com"
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.environmentVariables`

Environment variables of the Gradient server. The [configuration reference](https://wavelens.github.io/gradient/reference/configuration) lists every variable and its default. Set a variable to `null` to unset it. Secrets belong into `services.gradient.secrets`.

**Type:** `lazy attribute set of (null or boolean or signed integer or string or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GRADIENT_GC_INTERVAL_SECS = 600;
  GRADIENT_OIDC_CLIENT_ID = "gradient";
  GRADIENT_OIDC_DISCOVERY_URL = "https://id.example.com/.well-known/openid-configuration";
  GRADIENT_OIDC_ENABLE = true;
}
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.localWorker`

Whether to register the `services.gradient.worker` on this host automatically, with an ID from the hostname and a token and peers file from the first start. The state-declared team `server` is part of every new project.

**Type:** `boolean`

**Default:**

```nix
config.services.gradient.worker.enable
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.nginx.enable`

Whether to enable an nginx virtual host for Gradient.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.nginx.exposeProto`

Whether to enable `/proto` for remote workers and federation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.nginx.frontend`

Whether to enable serving the Gradient web frontend.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.postgres.enable`

Whether to enable a local PostgreSQL database for Gradient.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.cryptFile`

File containing the key used to encrypt secrets in the database.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.databaseUrlFile`

File containing the secret behind `GRADIENT_DATABASE_URL_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.githubAppPrivateKeyFile`

File containing the secret behind `GRADIENT_GITHUB_APP_PRIVATE_KEY_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.githubAppWebhookSecretFile`

File containing the secret behind `GRADIENT_GITHUB_APP_WEBHOOK_SECRET_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.jwtFile`

File containing the secret used to sign JWTs.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.metricsTokenFile`

File containing the secret behind `GRADIENT_METRICS_TOKEN_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.oidcClientSecretFile`

File containing the secret behind `GRADIENT_OIDC_CLIENT_SECRET_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.s3SecretAccessKeyFile`

File containing the secret behind `GRADIENT_S3_SECRET_ACCESS_KEY_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.scimTokenFile`

File containing the secret behind `GRADIENT_SCIM_TOKEN_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.smtpPasswordFile`

File containing the secret behind `GRADIENT_EMAIL_SMTP_PASSWORD_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.secrets.sshHostKeyFile`

File containing the secret behind `GRADIENT_SSH_HOST_KEY_FILE`, loaded as a systemd credential.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.state`

Declarative Gradient state, written as JSON to the server's state file. The [state reference](https://wavelens.github.io/gradient/reference/state) documents the available fields. Fields naming an entry, such as `name`, `username` and `display_name`, default to its attribute name. Files in `password_file`, `private_key_file`, `signing_key_file`, `key_file`, `token_file`, `secret_file`, `access_token_file` and the secret files of task actions become systemd credentials of the server.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  users.alice = {
    email = "alice@example.com";
    password_file = "/etc/gradient/secrets/alice_password";
    superuser = true;
  };
  projects.acme-corp = {
    private_key_file = "/etc/gradient/secrets/acme_ssh_key";
    created_by = "alice";
  };
  tasks.web-app = {
    project = "acme-corp";
    repository = "https://github.com/acme-corp/web-app.git";
    wildcard = "nixosConfigurations.*.config.system.build.toplevel";
    created_by = "alice";
    triggers = [
      {
        type = "polling";
        config.interval_secs = 300;
      }
    ];
  };
  caches.main-cache = {
    signing_key_file = "/etc/gradient/secrets/main_cache_key";
    projects = [ "acme-corp" ];
    created_by = "alice";
  };
}
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.state.validate`

Whether to check the state option with the server's `--state-validate` flag at build time. Schema and reference errors then fail at build time instead of at runtime.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/default.nix)

## `services.gradient.worker.enable`

Whether to enable the Gradient worker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.packages.git`

Git package available to the worker for cloning repositories.

**Type:** `package`

**Default:**

```nix
config.programs.git.package
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.packages.gradient`

The gradient package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gradient
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.packages.nix`

Nix package providing the `nix` for system feature detection. The default is Gradient's Nix fork, matching the worker's embedded evaluator.

**Type:** `package`

**Default:**

```nix
config.services.gradient.worker.packages.gradient.nix
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.packages.ssh`

OpenSSH package used as `GIT_SSH_COMMAND` to fetch private flake inputs.

**Type:** `package`

**Default:**

```nix
config.programs.ssh.package
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.environmentVariables`

Environment variables of the Gradient worker. The [configuration reference](https://wavelens.github.io/gradient/reference/configuration) lists every variable and its default. Set a variable to `null` to unset it.

**Type:** `lazy attribute set of (null or boolean or signed integer or string or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GRADIENT_WORKER_BUILD_MAX_CONCURRENT = 8;
}
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.id`

UUID identifying the worker to the Gradient server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"00000000-0000-0000-0000-000000000000"
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.peersFile`

File of peer tokens for challenge-response authentication with the server, with `peer_id:token` per line and `#` starting a comment.

```
<uuid>:<token>
*:<token>
```

Use peer ID `*` to match any UUID in the server's challenge. Tokens are 48 byte random secrets, for example from `openssl rand -base64 48`. Register them via the API through `POST /api/v1/projects/{project}/workers`. Set it to `null` for open mode without authentication; avoid that in a production setup.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)

## `services.gradient.worker.serverUrl`

WebSocket URL of the Gradient server the worker connects to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wss://gradient.example.com/proto"
```

**Declared in:** [nixos/modules/services/continuous-integration/gradient/worker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/gradient/worker.nix)
