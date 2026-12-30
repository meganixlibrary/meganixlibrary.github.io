---
title: "programs.opkssh"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/opkssh.html"
license: "MIT"
options: 3
---

# programs.opkssh

## `programs.opkssh.enable`

Whether to enable enable the OpenPubkey SSH client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/opkssh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opkssh.nix)

## `programs.opkssh.package`

The opkssh package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.opkssh
```

**Declared in:** [home-manager/modules/programs/opkssh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opkssh.nix)

## `programs.opkssh.settings`

Configuration written to `$HOME/.opk/config.yml`. See <https://github.com/openpubkey/opkssh/blob/main/docs/config.md#client-config-opkconfigyml>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
default_provider = "kanidm";

providers = [
  {
    alias = "kanidm";
    issuer = "https://idm.example.com/oauth2/openid/opkssh";
    client_id = "opkssh";
    scopes = "openid email profile";
    redirect_uris = [
      "http://localhost:3000/login-callback"
      "http://localhost:10001/login-callback"
      "http://localhost:11110/login-callback"
    ];
  };
];
}
```

**Declared in:** [home-manager/modules/programs/opkssh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/opkssh.nix)
