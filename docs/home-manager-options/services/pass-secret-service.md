---
title: "services.pass-secret-service"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pass-secret-service.html"
license: "MIT"
options: 3
---

# services.pass-secret-service

## `services.pass-secret-service.enable`

Whether to enable Pass libsecret service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pass-secret-service.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pass-secret-service.nix)

## `services.pass-secret-service.package`

The pass-secret-service package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pass-secret-service
```

**Declared in:** [home-manager/modules/services/pass-secret-service.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pass-secret-service.nix)

## `services.pass-secret-service.storePath`

Absolute path to the password store. If the `programs.password-store` module is enabled, the `programs.password-store.settings.PASSWORD_STORE_DIR` option will be checked, if found it will be inherited as the default.

**Type:** `null or string`

**Default:**

```nix
"$HOME/.password-store"
```

**Example:**

```nix
"/home/user/.local/share/password-store"
```

**Declared in:** [home-manager/modules/services/pass-secret-service.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pass-secret-service.nix)
