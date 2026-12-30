---
title: "services.davmail"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.davmail"
license: "MIT"
options: 3
---

# services.davmail

## `services.davmail.enable`

Whether to enable davmail, an MS Exchange gateway.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/davmail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/davmail.nix)

## `services.davmail.config`

Davmail configuration. Refer to <http://davmail.sourceforge.net/serversetup.html> and <http://davmail.sourceforge.net/advanced.html> for details on supported values.

**Type:** `davmail config type (str, int, bool or attribute set thereof)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  davmail.allowRemote = true;
  davmail.imapPort = 55555;
  davmail.bindAddress = "10.0.1.2";
  davmail.smtpSaveInSent = true;
  davmail.folderSizeLimit = 10;
  davmail.caldavAutoSchedule = false;
  log4j.logger.rootLogger = "DEBUG";
}
```

**Declared in:** [nixos/modules/services/mail/davmail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/davmail.nix)

## `services.davmail.url`

Outlook Web Access URL to access the exchange server, i.e. the base webmail URL.

**Type:** `string`

**Example:**

```nix
"https://outlook.office365.com/EWS/Exchange.asmx"
```

**Declared in:** [nixos/modules/services/mail/davmail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/davmail.nix)
