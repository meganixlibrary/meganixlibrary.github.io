---
title: "programs.openstackclient"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/openstackclient.html"
license: "MIT"
options: 4
---

# programs.openstackclient

## `programs.openstackclient.enable`

Whether to enable OpenStack command-line client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/openstackclient.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/openstackclient.nix)

## `programs.openstackclient.package`

The openstackclient package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.openstackclient
```

**Declared in:** [home-manager/modules/programs/openstackclient.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/openstackclient.nix)

## `programs.openstackclient.cloudsPublicSettings`

Whole-file public cloud configuration, including the `public-clouds` mapping.

Configuration written to `$XDG_CONFIG_HOME/openstack/clouds-public.yaml`. See <https://docs.openstack.org/python-openstackclient/latest/configuration/index.html#clouds-public-yaml>.

**Type:** `attribute set of (YAML 1.1 value or (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  public-clouds.example-cloud = {
    auth = {
      auth_url = "https://identity.cloud.example.com/v2.0";
    };
  };
};
```

**Declared in:** [home-manager/modules/programs/openstackclient.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/openstackclient.nix)

## `programs.openstackclient.cloudsSettings`

Whole-file configuration for the OpenStack client, including `clouds`, `cache`, and `client` settings.

Do not include passwords, tokens, or application credential secrets here, as they will be publicly readable in the Nix store. Use the runtime environment or an externally managed `secure.yaml` file. Configuration written to `$XDG_CONFIG_HOME/openstack/clouds.yaml`. See <https://docs.openstack.org/python-openstackclient/latest/configuration/index.html#clouds-yaml>.

**Type:** `attribute set of (YAML 1.1 value or (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  clouds = {
    my-infra = {
      auth = {
        project_id = "0123456789abcdef0123456789abcdef";
        username = "openstack";
      };
      cloud = "example-cloud";
      interface = "internal";
      region_name = "XXX";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/openstackclient.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/openstackclient.nix)
