---
title: "programs.docker-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/docker-cli.html"
license: "MIT"
options: 5
---

# programs.docker-cli

## `programs.docker-cli.enable`

Whether to enable management of docker client config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/docker-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/docker-cli.nix)

## `programs.docker-cli.configDir`

Directory to store configuration and state. This also sets \$DOCKER_CONFIG.

**Type:** `string`

**Default:**

```nix
if config.xdg.enable && lib.versionAtLeast config.home.stateVersion "26.05" then
  "$XDG_CONFIG_HOME/docker"
else
  ".docker"
```

**Example:**

```nix
${config.xdg.configHome}/docker
```

**Declared in:** [home-manager/modules/programs/docker-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/docker-cli.nix)

## `programs.docker-cli.contexts`

Attribute set of Docker context configurations. Each attribute name becomes the context Name; overriding requires lib.mkForce. See: \<https://docs.docker.com/engine/manage-resources/contexts/

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  example = {
    Metadata = { Description = "example1"; };
    Endpoints.docker.Host = "unix://example2";
  };
}
```

**Declared in:** [home-manager/modules/programs/docker-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/docker-cli.nix)

## `programs.docker-cli.contexts.<name>.Name`

Name of the Docker context. Defaults to the attribute name (the \<name> in programs.docker-cli.contexts.\<name>). Overriding requires lib.mkForce.

**Type:** `string` (read only)

**Declared in:** [home-manager/modules/programs/docker-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/docker-cli.nix)

## `programs.docker-cli.settings`

Available configuration options for the Docker CLI see: <https://docs.docker.com/reference/cli/docker/#docker-cli-configuration-file-configjson-properties>

These settings are written to the world-readable Nix store, so avoid putting registry credentials or proxy passwords here. For registry credentials, Docker's `credsStore` or `credHelpers` settings can keep them in a credential helper instead; see [Docker credential stores](https://docs.docker.com/reference/cli/docker/login/#credential-stores). Because Home Manager links `config.json` read-only, `docker login` still reports an error when it adds a registry to that file, even after the credential helper has stored the credential. You can store the credential with the helper's own `store` command instead.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "proxies" = {
    "default" = {
      "httpProxy" = "http://proxy.example.org:3128";
      "httpsProxy" = "http://proxy.example.org:3128";
      "noProxy" = "localhost";
    };
  };
```

**Declared in:** [home-manager/modules/programs/docker-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/docker-cli.nix)
