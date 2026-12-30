---
title: "services.comodoro"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/comodoro.html"
license: "MIT"
options: 5
---

# services.comodoro

## `services.comodoro.enable`

Whether to enable Comodoro server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/comodoro.nix)

## `services.comodoro.package`

The comodoro package to use.

**Type:** `package`

**Default:**

```nix
pkgs.comodoro
```

**Declared in:** [home-manager/modules/services/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/comodoro.nix)

## `services.comodoro.environment`

Extra environment variables to be exported in the service.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PASSWORD_STORE_DIR = "~/.password-store";
}
```

**Declared in:** [home-manager/modules/services/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/comodoro.nix)

## `services.comodoro.preset`

Use configuration from the given preset as defined in the configuration file.

**Type:** `non-empty string`

**Declared in:** [home-manager/modules/services/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/comodoro.nix)

## `services.comodoro.protocols`

Define protocols the server should use to accept requests.

**Type:** `non-empty (list of non-empty string)`

**Declared in:** [home-manager/modules/services/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/comodoro.nix)
