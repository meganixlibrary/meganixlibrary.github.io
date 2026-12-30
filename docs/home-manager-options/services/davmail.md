---
title: "services.davmail"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/davmail.html"
license: "MIT"
options: 4
---

# services.davmail

## `services.davmail.enable`

Whether to enable DavMail, an MS Exchange gateway..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/davmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/davmail.nix)

## `services.davmail.package`

The davmail package to use.

**Type:** `package`

**Default:**

```nix
pkgs.davmail
```

**Declared in:** [home-manager/modules/services/davmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/davmail.nix)

## `services.davmail.imitateOutlook`

Whether DavMail pretends to be Outlook.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/davmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/davmail.nix)

## `services.davmail.settings`

Davmail configuration. Refer to <http://davmail.sourceforge.net/serversetup.html> and <http://davmail.sourceforge.net/advanced.html> for details on supported values.

The generated properties file is written to the world-readable Nix store, so avoid putting secrets such as `davmail.proxyPassword`, `davmail.ssl.keystorePass`, `davmail.ssl.keyPass`, or OAuth refresh tokens here. By default, the module points `davmail.oauth.tokenFilePath` at `$XDG_STATE_HOME/davmail-tokens` so that persisted tokens stay out of the store.

**Type:** `attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "davmail.allowRemote" = true;
  "davmail.bindAddress" = "10.0.1.2";
  "davmail.caldavAutoSchedule" = false;
  "davmail.folderSizeLimit" = 10;
  "davmail.imapPort" = 55555;
  "davmail.smtpSaveInSent" = true;
  "davmail.url" = "https://outlook.office365.com/EWS/Exchange.asmx";
  "log4j.logger.rootLogger" = "DEBUG";
}
```

**Declared in:** [home-manager/modules/services/davmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/davmail.nix)
