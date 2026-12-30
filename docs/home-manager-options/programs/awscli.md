---
title: "programs.awscli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/awscli.html"
license: "MIT"
options: 6
---

# programs.awscli

## `programs.awscli.enable`

Whether to enable AWS CLI tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/awscli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/awscli.nix)

## `programs.awscli.package`

The aws package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.awscli2
```

**Declared in:** [home-manager/modules/programs/awscli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/awscli.nix)

## `programs.awscli.configFile`

Location of the configuration file. Defaults to `~/.aws/config`, matching the upstream `aws` CLI default, or to `$XDG_CONFIG_HOME/aws/config` when [`home.preferXdgDirectories`](../home.md#homepreferxdgdirectories) is enabled. The `AWS_CONFIG_FILE` environment variable is exported automatically whenever this path differs from the upstream default so the AWS CLI reads configuration from the same location.

**Type:** `string`

**Default:**

```nix
if config.home.preferXdgDirectories then
  "${config.xdg.configHome}/aws/config"
else
  "${config.home.homeDirectory}/.aws/config"
```

**Example:**

```nix
"${config.xdg.configHome}/aws/config"
```

**Declared in:** [home-manager/modules/programs/awscli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/awscli.nix)

## `programs.awscli.credentials`

Configuration written to [`programs.awscli.credentialsFile`](#programsawsclicredentialsfile).

For security reasons, never store cleartext passwords here. We recommend that you use `credential_process` option to retrieve the IAM credentials from your favorite password manager during runtime, or use AWS IAM Identity Center to get short-term credentials.

See <https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html>.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "default" = {
    "credential_process" = "${pkgs.pass}/bin/pass show aws";
  };
};
```

**Declared in:** [home-manager/modules/programs/awscli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/awscli.nix)

## `programs.awscli.credentialsFile`

Location of the credentials file. Defaults to `~/.aws/credentials`, matching the upstream `aws` CLI default, or to `$XDG_CONFIG_HOME/aws/credentials` when [`home.preferXdgDirectories`](../home.md#homepreferxdgdirectories) is enabled. The `AWS_SHARED_CREDENTIALS_FILE` environment variable is exported automatically whenever this path differs from the upstream default so the AWS CLI reads credentials from the same location.

**Type:** `string`

**Default:**

```nix
if config.home.preferXdgDirectories then
  "${config.xdg.configHome}/aws/credentials"
else
  "${config.home.homeDirectory}/.aws/credentials"
```

**Example:**

```nix
"${config.home.homeDirectory}/dotfiles/aws/credentials"
```

**Declared in:** [home-manager/modules/programs/awscli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/awscli.nix)

## `programs.awscli.settings`

Configuration written to [`programs.awscli.configFile`](#programsawscliconfigfile).

See <https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html> for supported values.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "default" = {
    region = "eu-west-3";
    output = "json";
  };
};
```

**Declared in:** [home-manager/modules/programs/awscli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/awscli.nix)
