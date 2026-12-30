---
title: "services.pizauth"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pizauth.html"
license: "MIT"
options: 12
---

# services.pizauth

## `services.pizauth.enable`

Whether to enable Pizauth, a commandline OAuth2 authentication daemon .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.package`

The pizauth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pizauth
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts`

Pizauth accounts that should be configured

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.authUri`

The OAuth2 server's authentication URI.

**Type:** `string`

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.clientId`

The OAuth2 client ID.

**Type:** `string`

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.clientSecret`

The OAuth2 client secret.

This value is written verbatim to `pizauth.conf` in the world-readable Nix store, and there is no runtime file or command lookup. Do not use it for a confidential secret.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.extraConfig`

Additional configuration that will be added to the account configuration. See pizauth.conf(5) for available options.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.loginHint`

An optional login hint for the account provider.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.name`

Unique identifier of the account. This is set to the attribute name of the account configuration.

**Type:** `string` (read only)

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.scopes`

The scopes which the OAuth2 token will give access to. Optional. Note that Office365 requires the non-standard "offline_access" scope to be specified in order for pizauth to be able to operate successfully.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "https://outlook.office365.com/IMAP.AccessAsUser.All"
  "https://outlook.office365.com/SMTP.Send"
  "offline_access"
]
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.accounts.<name>.tokenUri`

The OAuth2 server's token URI.

**Type:** `string`

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)

## `services.pizauth.extraConfig`

Additional global configuration. See pizauth.conf(5) for a available options.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/pizauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pizauth.nix)
