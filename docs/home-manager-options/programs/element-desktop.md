---
title: "programs.element-desktop"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/element-desktop.html"
license: "MIT"
options: 4
---

# programs.element-desktop

## `programs.element-desktop.enable`

Whether to enable element-desktop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/element-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/element-desktop.nix)

## `programs.element-desktop.package`

The element-desktop package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.element-desktop
```

**Declared in:** [home-manager/modules/programs/element-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/element-desktop.nix)

## `programs.element-desktop.profiles`

Extra profiles for Element. Those can be accessed using the "--profile \$NAME" flag. The same warning and options apply here.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    work = {
      default_server_config = {
        "m.homeserver" = {
            base_url = "https://matrix-client.matrix.org";
            server_name = "matrix.org";
        };
        "m.identity_server" = {
            base_url = "https://vector.im";
        };
      };
    };
    home = {
      disable_custom_urls = false;
      disable_guests = false;
      disable_login_language_selector = false;
      disable_3pid_login = false;
    };
    other = {
      force_verification = false;
      brand = "Element";
      integrations_ui_url = "https://scalar.vector.im/";
      integrations_rest_url = "https://scalar.vector.im/api";
    };
  }
''
```

**Declared in:** [home-manager/modules/programs/element-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/element-desktop.nix)

## `programs.element-desktop.settings`

Configuration settings for Element's default profiles. WARNING: Element doesn't combine this config with the defaults, so make sure to configure most options. For details about this behavior and available configuration options see: <https://github.com/element-hq/element-web/blob/develop/docs/config.md>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    default_server_config = {
      "m.homeserver" = {
          base_url = "https://matrix-client.matrix.org";
          server_name = "matrix.org";
      };
      "m.identity_server" = {
          base_url = "https://vector.im";
      };
    };
    disable_custom_urls = false;
    disable_guests = false;
    disable_login_language_selector = false;
    disable_3pid_login = false;
    force_verification = false;
    brand = "Element";
    integrations_ui_url = "https://scalar.vector.im/";
    integrations_rest_url = "https://scalar.vector.im/api";
  }
''
```

**Declared in:** [home-manager/modules/programs/element-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/element-desktop.nix)
