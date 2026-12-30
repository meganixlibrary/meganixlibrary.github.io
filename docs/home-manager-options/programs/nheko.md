---
title: "programs.nheko"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nheko.html"
license: "MIT"
options: 3
---

# programs.nheko

## `programs.nheko.enable`

Whether to enable Qt desktop client for Matrix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nheko.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nheko.nix)

## `programs.nheko.package`

The nheko package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nheko
```

**Declared in:** [home-manager/modules/programs/nheko.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nheko.nix)

## `programs.nheko.settings`

Attribute set of Nheko preferences (converted to an INI file).

For now, it is recommended to run nheko and sign-in before filling in the configuration settings in this module, as nheko writes the access token to `$XDG_CONFIG_HOME/nheko/nheko.conf` the first time we sign in, and we need that data into these settings for the correct functionality of the application.

This a temporary inconvenience, however, as nheko has plans to [move the authentication stuff into the secret storage](https://github.com/Nheko-Reborn/nheko/issues/1591).

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general.disableCertificateValidation = false;
  auth = {
    accessToken = "SECRET";
    deviceId = "MY_DEVICE";
    homeServer = "https://matrix-client.matrix.org:443";
    userId = "@@user:matrix.org";
  };
  settings.scaleFactor = 1.0;
  sidebar.width = 416;
  user = {
    alertOnNotification = true;
    animateImagesOnHover = false;
    "sidebar\\roomListWidth" = 308;
  };
}
```

**Declared in:** [home-manager/modules/programs/nheko.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nheko.nix)
