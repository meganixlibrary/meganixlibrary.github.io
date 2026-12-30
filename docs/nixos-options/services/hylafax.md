---
title: "services.hylafax"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hylafax"
license: "MIT"
options: 28
---

# services.hylafax

## `services.hylafax.enable`

Whether to enable HylaFAX server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.package`

The HylaFAX package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hylafaxplus
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.areaCode`

Area code for server and all modems.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"30"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.autostart`

Autostart the HylaFAX queue manager at system start. If this is `false`, the queue manager will still be started if there are pending jobs or if a user tries to connect to it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.commonModemConfig`

Attribute set of default values for modem config files `etc/config.*`. Values can be either strings or integers (which will be added to the config file verbatimly) or lists thereof (which will be translated to multiple lines with the same configuration key). Boolean values are translated to "Yes" or "No". The default contains some reasonable configuration to yield an operational system.

Think twice before changing paths of fax-processing scripts.

**Type:** `attribute set of ((list of ((string or signed integer convertible to it) or boolean convertible to it)) or ((string or signed integer convertible to it) or boolean convertible to it) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  InternationalPrefix = "00";
  LongDistancePrefix = "0";
}
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.countryCode`

Country code for server and all modems.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"49"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxcron.enable.frequency`

Purges old files from the spooling area with `faxcron` with the given frequency (see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html))

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxcron.enable.spoolInit`

Whether to enable purging old files from the spooling area with `faxcron` each time the spooling area is initialized .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxcron.infoDays`

Set the expiration time for data in the remote machine information directory in days.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxcron.logDays`

Set the expiration time for session trace log files in days.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxcron.rcvDays`

Set the expiration time for files in the received facsimile queue in days.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
7
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxqConfig`

Attribute set of lines for the global faxq config file `etc/config`. Values can be either strings or integers (which will be added to the config file verbatimly) or lists thereof (which will be translated to multiple lines with the same configuration key). Boolean values are translated to "Yes" or "No". The default contains some reasonable configuration to yield an operational system.

**Type:** `attribute set of ((list of ((string or signed integer convertible to it) or boolean convertible to it)) or ((string or signed integer convertible to it) or boolean convertible to it) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  InternationalPrefix = "00";
  LongDistancePrefix = "0";
}
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxqclean.enable.frequency`

Purges old files from the spooling area with `faxcron` with the given frequency (see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)).

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxqclean.enable.spoolInit`

Whether to enable purging old files from the spooling area with `faxqclean` each time the spooling area is initialized .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxqclean.archiving`

Enable or suppress job archiving: `never` disables job archiving, `as-flagged` archives jobs that have been flagged for archiving by sendfax, `always` forces archiving of all jobs. See also `sendfax(1)` and `faxqclean(8)`.

**Type:** `one of "never", "as-flagged", "always"`

**Default:**

```nix
"as-flagged"
```

**Example:**

```nix
"always"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxqclean.docqMinutes`

Set the document age threshold (in minutes) that controls how long unreferenced files may reside in the docq directory.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
60
```

**Example:**

```nix
24*60
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.faxqclean.doneqMinutes`

Set the job age threshold (in minutes) that controls how long jobs may reside in the doneq directory.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
15
```

**Example:**

```nix
24*60
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.hfaxdConfig`

Attribute set of lines for the global hfaxd config file `etc/hfaxd.conf`. Values can be either strings or integers (which will be added to the config file verbatimly) or lists thereof (which will be translated to multiple lines with the same configuration key). Boolean values are translated to "Yes" or "No". The default contains some reasonable configuration to yield an operational system.

**Type:** `attribute set of ((list of ((string or signed integer convertible to it) or boolean convertible to it)) or ((string or signed integer convertible to it) or boolean convertible to it) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RecvqProtection = "0400";
}
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.internationalPrefix`

International prefix for server and all modems.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"00"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.longDistancePrefix`

Long distance prefix for server and all modems.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.modems`

Description of installed modems. At least on modem must be defined to enable the HylaFAX server.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ttyS1 = {
    config = {
      FAXNumber = "123456";
      LocalIdentifier = "Smith";
    };
    type = "cirrus";
  };
}
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.modems.<name>.config`

Attribute set of values for the given modem. Values can be either strings or integers (which will be added to the config file verbatimly) or lists thereof (which will be translated to multiple lines with the same configuration key). Boolean values are translated to "Yes" or "No". The default contains some reasonable configuration to yield an operational system.

Options defined here override options in `commonModemConfig` for this modem.

**Type:** `attribute set of ((list of ((string or signed integer convertible to it) or boolean convertible to it)) or ((string or signed integer convertible to it) or boolean convertible to it) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  AreaCode = "49";
  FAXNumber = "123456";
  LocalCode = "30";
  LocalIdentifier = "LostInBerlin";
}
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.modems.<name>.name`

Name of modem device, will be searched for in `/dev`.

**Type:** `non-empty string`

**Example:**

```nix
"ttyS1"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.modems.<name>.type`

Name of modem configuration file, will be searched for in `config` in the spooling area directory.

**Type:** `non-empty string`

**Example:**

```nix
"cirrus"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.sendmailPath`

Path to `sendmail` program. The default uses the local sendmail wrapper (see `config.services.mail.sendmailSetuidWrapper`), otherwise the `false` binary to cause an error if used.

**Type:** `absolute path`

**Example:**

```nix
lib.getExe' config.services.postfix.package "sendmail"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.spoolAreaPath`

The spooling area will be created/maintained at the location given here.

**Type:** `absolute path`

**Default:**

```nix
"/var/spool/fax"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.spoolExtraInit`

Additional shell code that is executed within the spooling area directory right after its setup.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"chmod 0755 .  # everyone may read my faxes"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)

## `services.hylafax.userAccessFile`

The `hosts.hfaxd` file entry in the spooling area will be symlinked to the location given here. This file must exist and be readable only by the `uucp` user. See `hosts.hfaxd(5)` for details. The example shown below permits access for all users. Note that host-based access can be controlled with `config.systemd.sockets.hylafax-hfaxd.listenStreams`; by default, only `127.0.0.1` is permitted to connect.

```
  environment.etc."hosts.hfaxd" = {
    mode = "0600";
    user = "uucp";
    text = ".*";
  };
```

**Type:** `absolute path`

**Default:**

```nix
"/etc/hosts.hfaxd"
```

**Declared in:** [nixos/modules/services/networking/hylafax/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hylafax/options.nix)
