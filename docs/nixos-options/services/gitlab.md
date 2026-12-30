---
title: "services.gitlab"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gitlab"
license: "MIT"
options: 102
---

# services.gitlab

## `services.gitlab.enable`

Enable the gitlab service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.packages.gitaly`

The gitaly package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitaly
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.packages.gitlab`

The gitlab package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitlab
```

**Example:**

```nix
gitlab-ee
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.packages.gitlab-shell`

The gitlab-shell package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitlab-shell
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.packages.gitlab-workhorse`

The gitlab-workhorse package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitlab-workhorse
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.packages.pages`

The gitlab-pages package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitlab-pages
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.backup.keepTime`

How long to keep the backups around, in hours. `0` means “keep forever”.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
48
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.backup.path`

GitLab path for backups.

**Type:** `string`

**Default:**

```nix
config.services.gitlab.statePath + "/backup"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.backup.skip`

Directories to exclude from the backup. The example excludes CI artifacts and LFS objects from the backups. The `tar` option skips the creation of a tar file.

Refer to <https://docs.gitlab.com/ee/raketasks/backup_restore.html#excluding-specific-directories-from-the-backup> for more information.

**Type:** `one of "db", "uploads", "builds", "artifacts", "lfs", "registry", "pages", "repositories", "tar" or list of (one of "db", "uploads", "builds", "artifacts", "lfs", "registry", "pages", "repositories", "tar")`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "artifacts"
  "lfs"
]
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.backup.startAt`

The time(s) to run automatic backup of GitLab state. Specified in systemd's time format; see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string or list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"03:00"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.backup.uploadOptions`

GitLab automatic upload specification. Tells GitLab to upload the backup to a remote location when done.

Attributes specified here are added under `production -> backup -> upload` in `config/gitlab.yml`.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # Fog storage connection settings, see http://fog.io/storage/
  connection = {
    provider = "AWS";
    region = "eu-north-1";
    aws_access_key_id = "AKIAXXXXXXXXXXXXXXXX";
    aws_secret_access_key = { _secret = config.deployment.keys.aws_access_key.path; };
  };

  # The remote 'directory' to store your backups in.
  # For S3, this would be the bucket name.
  remote_directory = "my-gitlab-backups";

  # Use multipart uploads when file size reaches 100MB, see
  # http://docs.aws.amazon.com/AmazonS3/latest/dev/uploadobjusingmpu.html
  multipart_chunk_size = 104857600;

  # Turns on AWS Server-Side Encryption with Amazon S3-Managed Keys for backups, this is optional
  encryption = "AES256";

  # Specifies Amazon S3 storage class to use for backups, this is optional
  storage_class = "STANDARD";
};
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.databaseCreateLocally`

Whether a database should be automatically created on the local host. Set this to `false` if you plan on provisioning a local database yourself. This has no effect if [`services.gitlab.databaseHost`](#servicesgitlabdatabasehost) is customized.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.databaseHost`

GitLab database hostname. An empty string means “use local unix socket connection”.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.databaseName`

GitLab database name.

**Type:** `string`

**Default:**

```nix
"gitlab"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.databasePasswordFile`

File containing the GitLab database user password.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.databasePool`

Database connection pool size.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.databaseUsername`

GitLab database user.

**Type:** `string`

**Default:**

```nix
"gitlab"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.extraConfig`

Extra options to be added under `production` in `config/gitlab.yml`, as a nix attribute set.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting `config/gitlab.yml` file, the `production.omniauth.providers[0].args.client_options.secret` key will be set to the contents of the `/var/keys/gitlab_oidc_secret` file.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gitlab = {
    default_projects_features = {
      builds = false;
    };
  };
  omniauth = {
    enabled = true;
    auto_sign_in_with_provider = "openid_connect";
    allow_single_sign_on = ["openid_connect"];
    block_auto_created_users = false;
    providers = [
      {
        name = "openid_connect";
        label = "OpenID Connect";
        args = {
          name = "openid_connect";
          scope = ["openid" "profile"];
          response_type = "code";
          issuer = "https://keycloak.example.com/auth/realms/My%20Realm";
          discovery = true;
          client_auth_method = "query";
          uid_field = "preferred_username";
          client_options = {
            identifier = "gitlab";
            secret = { _secret = "/var/keys/gitlab_oidc_secret"; };
            redirect_uri = "https://git.example.com/users/auth/openid_connect/callback";
          };
        };
      }
    ];
  };
};
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.extraDatabaseConfig`

Extra configuration in config/database.yml.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.extraEnv`

Additional environment variables for the GitLab environment.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.extraGitlabRb`

Extra configuration to be placed in config/extra-gitlab.rb. This can be used to add configuration not otherwise exposed through this module's options.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  if Rails.env.production?
    Rails.application.config.action_mailer.delivery_method = :sendmail
    ActionMailer::Base.delivery_method = :sendmail
    ActionMailer::Base.sendmail_settings = {
      location: "/run/wrappers/bin/sendmail",
      arguments: "-i -t"
    }
  end
''
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.extraShellConfig`

Extra configuration to merge into shell-config.yml

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.group`

Group to run gitlab and all related services.

**Type:** `string`

**Default:**

```nix
"gitlab"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.host`

GitLab host name. Used e.g. for copy-paste URLs.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.https`

Whether gitlab prints URLs with https as scheme.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.initialRootEmail`

Initial email address of the root account if this is a new install.

**Type:** `string`

**Default:**

```nix
"admin@local.host"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.initialRootPasswordFile`

File containing the initial password of the root account if this is a new install.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.logrotate.enable`

Enable rotation of log files.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.logrotate.frequency`

How often to rotate the logs.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.logrotate.keep`

How many rotations to keep.

**Type:** `signed integer`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.enable`

Whether to enable the GitLab Pages service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings`

Configuration options to set in the GitLab Pages config file.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting configuration file, the `auth-client-secret` and `auth-secret` keys will be set to the contents of the `/var/keys/auth-client-secret` and `/var/keys/auth-secret` files respectively.

**Type:** `open submodule of attribute set of (null or string or signed integer or boolean or (attribute set))`

**Example:**

```nix
{
  pages-domain = "example.com";
  auth-client-id = "generated-id-xxxxxxx";
  auth-client-secret = { _secret = "/var/keys/auth-client-secret"; };
  auth-redirect-uri = "https://projects.example.com/auth";
  auth-secret = { _secret = "/var/keys/auth-secret"; };
  auth-server = "https://gitlab.example.com";
}
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.artifacts-server`

API URL to proxy artifact requests to.

**Type:** `null or string`

**Default:**

```nix
"http(s)://<services.gitlab.host>/api/v4"
```

**Example:**

```nix
"https://gitlab.example.com/api/v4"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.gitlab-server`

Public GitLab server URL.

**Type:** `null or string`

**Default:**

```nix
"http(s)://<services.gitlab.host>"
```

**Example:**

```nix
"https://gitlab.example.com"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.internal-gitlab-server`

Internal GitLab server used for API requests, useful if you want to send that traffic over an internal load balancer. By default, the value of `services.gitlab.pages.settings.gitlab-server` is used.

**Type:** `null or string`

**Default:**

```nix
"http(s)://<services.gitlab.host>"
```

**Example:**

```nix
"https://gitlab.example.internal"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.listen-http`

The address(es) to listen on for HTTP requests.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.listen-https`

The address(es) to listen on for HTTPS requests.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.listen-proxy`

The address(es) to listen on for proxy requests.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1:8090"
]
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.pages-domain`

The domain to serve static pages on.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.pages.settings.pages-root`

The directory where pages are stored.

**Type:** `string`

**Default:**

```nix
config.services.gitlab.extraConfig.production.shared.path + "/pages"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.port`

GitLab server port for copy-paste URLs, e.g. 80 or 443 if you're service over https.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.puma.threadsMax`

The maximum number of threads Puma should use per worker. This limits how many threads Puma will automatically spawn in response to requests. In contrast to workers, threads will never be able to run Ruby code in parallel, but give higher IO parallelism.

> **Note:** Each thread consumes memory and contributes to Global VM Lock contention, so be careful when increasing this.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.puma.threadsMin`

The minimum number of threads Puma should use per worker.

> **Note:** Each thread consumes memory and contributes to Global VM Lock contention, so be careful when increasing this.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.puma.workers`

The number of worker processes Puma should spawn. This controls the amount of parallel Ruby code can be executed. GitLab recommends `Number of CPU cores - 1`, but at least two.

> **Note:** Each worker consumes quite a bit of memory, so be careful when increasing this.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.redisUrl`

Redis URL for all GitLab services.

**Type:** `string`

**Default:**

```nix
"unix:/run/gitlab/redis.sock"
```

**Example:**

```nix
"redis://localhost:6379/"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.registry.enable`

Whether to enable GitLab container registry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.enableDelete`

Enable delete for manifests and blobs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.enableRedisCache`

Whether to enable redis as blob cache.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.package`

The gitlab-container-registry package to use. External container registries such as `pkgs.distribution` are not supported anymore since GitLab 16.0.0.

**Type:** `package`

**Default:**

```nix
pkgs.gitlab-container-registry
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.certFile`

Path to GitLab container registry certificate.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.databaseCreateLocally`

Whether a database should be automatically created on the local host. Set this to `false` if you plan to provision a local database yourself. This has no effect if [`services.gitlab.registry.settings.database.host`](#servicesgitlabregistrysettingsdatabasehost) is customized.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.defaultForProjects`

If GitLab container registry should be enabled by default for projects.

**Type:** `boolean`

**Default:**

```nix
config.services.gitlab.registry.enable
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.externalAddress`

External address used to access registry from the internet

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.externalPort`

External port used to access registry from the internet

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.garbageCollection.enable`

Whether to enable garbage collection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.garbageCollection.dates`

Specification (in the format described by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)) of the time at which the garbage collection will occur.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.host`

Address of the GitLab instance, Gitlab Contianer Registry connects to.

**Type:** `string`

**Default:**

```nix
config.services.gitlab.host
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.keyFile`

Path to GitLab container registry certificate key.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.redisPassword`

Set redis password.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.redisUrl`

Set redis host and port.

**Type:** `string`

**Default:**

```nix
"localhost:6379"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings`

GitLab container registry configuration.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.auth.token.issuer`

The name of the token issuer. The issuer inserts this into the token so it must match the value configured for the issuer.

**Type:** `string`

**Default:**

```nix
"gitlab-issuer"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.auth.token.realm`

The realm in which the registry server authenticates.

**Type:** `string`

**Default:**

```nix
"http${
  lib.optionalString (config.services.gitlab.https == true) "s"
}://${cfg.host}/jwt/auth"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.auth.token.rootcertbundle`

The absolute path to the root certificate bundle. This bundle contains the public part of the certificates used to sign authentication tokens.

**Type:** `absolute path` (read only)

**Default:**

```nix
config.services.gitlab.registry.certFile
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.auth.token.service`

The service being authenticated

**Type:** `string`

**Default:**

```nix
"container_registry"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.database.enabled`

Whether to enable the database metadata store.

"prefer" is a mode that uses the database as metadata store, but falls back to the filesystem store when it has not been imported yet into the database.

**Type:** `boolean or value "prefer" (singular enum)`

**Default:**

```nix
"prefer"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.database.dbname`

The database name that is used.

**Type:** `string`

**Default:**

```nix
"gitlab-container-registry"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.database.host`

The database host GitLab container registry connects to. An empty string means 'use local unix socket connection'

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.health.storagedriver.enabled`

Whether to enable storage driver health checks.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.health.storagedriver.threshold`

The number of times the check must fail before the state is marked as unhealthy

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.http.addr`

Address the contianer registry listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:4567"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.http.headers.X-Content-Type-Options`

Value the X-Content-Type-Options HTTP header should be set to. 'nosniff' is recommended by GitLab.

**Type:** `list of string`

**Default:**

```nix
[
  "nosniff"
]
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.log.fields.service`

The service name added to log messages

**Type:** `string`

**Default:**

```nix
"gitlab-container-registry"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.storage.cache.blobdescriptor`

Backend to use for caching.

**Type:** `string`

**Default:**

```nix
if config.services.gitlab.registry.enableRedisCache then "redis" else "inmemory"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.settings.version`

Version of the configuration file

**Type:** `string`

**Default:**

```nix
"0.1"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.storagePath`

GitLab container registry storage path for the filesystem storage backend. Set to null to configure another backend via settings.

**Type:** `null or absolute path`

**Default:**

```nix
if lib.versionAtLeast config.system.stateVersion "27.05" then
"/var/lib/gitlab-container-registry"
else
"/var/lib/docker-registry"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.registry.user`

User the registry runs as

**Type:** `string`

**Default:**

```nix
"gitlab-container-registry"
```

**Declared in:** [nixos/modules/services/misc/gitlab/container-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/container-registry.nix)

## `services.gitlab.secrets.activeRecordDeterministicKeyFile`

A file containing the secret used to encrypt some rails data in a deterministic way in the DB. This should not be the same as `services.gitlab.secrets.activeRecordPrimaryKeyFile`!

Make sure the secret is at ideally 32 characters and all random, no regular words or you'll be exposed to dictionary attacks.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.secrets.activeRecordPrimaryKeyFile`

A file containing the secret used to encrypt some rails data in the DB. This should not be the same as `services.gitlab.secrets.activeRecordDeterministicKeyFile`!

Make sure the secret is at ideally 32 characters and all random, no regular words or you'll be exposed to dictionary attacks.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.secrets.activeRecordSaltFile`

A file containing the salt for active record encryption in the DB.

Make sure the secret is at ideally 32 characters and all random, no regular words or you'll be exposed to dictionary attacks.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.secrets.dbFile`

A file containing the secret used to encrypt variables in the DB. If you change or lose this key you will be unable to access variables stored in database.

Make sure the secret is at least 32 characters and all random, no regular words or you'll be exposed to dictionary attacks.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.secrets.jwsFile`

A file containing the secret used to encrypt session keys. If you change or lose this key, users will be disconnected.

Make sure the secret is an RSA private key in PEM format. You can generate one with

openssl genrsa 2048

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.secrets.otpFile`

A file containing the secret used to encrypt secrets for OTP tokens. If you change or lose this key, users which have 2FA enabled for login won't be able to login anymore.

Make sure the secret is at least 32 characters and all random, no regular words or you'll be exposed to dictionary attacks.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.secrets.secretFile`

A file containing the secret used to encrypt variables in the DB. If you change or lose this key you will be unable to access variables stored in database.

Make sure the secret is at least 32 characters and all random, no regular words or you'll be exposed to dictionary attacks.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.sidekiq.concurrency`

How many processor threads to use for processing sidekiq background job queues. When null, the GitLab default is used.

See <https://docs.gitlab.com/ee/administration/sidekiq/extra_sidekiq_processes.html#manage-thread-counts-explicitly> for details.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.sidekiq.memoryKiller.enable`

Whether the Sidekiq MemoryKiller should be turned on. MemoryKiller kills Sidekiq when its memory consumption exceeds a certain limit.

See <https://docs.gitlab.com/ee/administration/operations/sidekiq_memory_killer.html> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.sidekiq.memoryKiller.graceTime`

The time MemoryKiller waits after noticing excessive memory consumption before killing Sidekiq.

**Type:** `signed integer`

**Default:**

```nix
900
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.sidekiq.memoryKiller.maxMemory`

The maximum amount of memory, in MiB, a Sidekiq worker is allowed to consume before being killed.

**Type:** `signed integer`

**Default:**

```nix
2000
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.sidekiq.memoryKiller.shutdownWait`

The time allowed for all jobs to finish before Sidekiq is killed forcefully.

**Type:** `signed integer`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.enable`

Enable gitlab mail delivery over SMTP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.enableStartTLSAuto`

Whether to try to use StartTLS.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.address`

Address of the SMTP server for GitLab.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.authentication`

Authentication type to use, see <http://api.rubyonrails.org/classes/ActionMailer/Base.html>

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.domain`

HELO domain to use for outgoing mail.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.opensslVerifyMode`

How OpenSSL checks the certificate, see <http://api.rubyonrails.org/classes/ActionMailer/Base.html>

**Type:** `string`

**Default:**

```nix
"peer"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.passwordFile`

File containing the password of the SMTP server for GitLab.

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.port`

Port of the SMTP server for GitLab.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.tls`

Whether to use TLS wrapper-mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.smtp.username`

Username of the SMTP server for GitLab.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.statePath`

GitLab state directory. Configuration, repositories and logs, among other things, are stored here.

The directory will be created automatically if it doesn't exist already. Its parent directories must be owned by either `root` or the user set in [`services.gitlab.user`](#servicesgitlabuser).

**Type:** `string`

**Default:**

```nix
"/var/gitlab/state"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.user`

User to run gitlab and all related services.

**Type:** `string`

**Default:**

```nix
"gitlab"
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)

## `services.gitlab.workhorse.config`

Configuration options to add to Workhorse's configuration file.

See <https://gitlab.com/gitlab-org/gitlab/-/blob/master/workhorse/config.toml.example> and <https://docs.gitlab.com/ee/development/workhorse/configuration.html> for examples and option documentation.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting configuration file, the `object_storage.s3.aws_secret_access_key` key will be set to the contents of the `/var/keys/aws_secret_access_key` file.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  object_storage.provider = "AWS";
  object_storage.s3 = {
    aws_access_key_id = "AKIAXXXXXXXXXXXXXXXX";
    aws_secret_access_key = { _secret = "/var/keys/aws_secret_access_key"; };
  };
};
```

**Declared in:** [nixos/modules/services/misc/gitlab/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitlab/default.nix)
