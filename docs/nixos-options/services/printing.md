---
title: "services.printing"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.printing"
license: "MIT"
options: 31
---

# services.printing

## `services.printing.enable`

Whether to enable printing support through the CUPS daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.package`

The cups package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cups
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.allowFrom`

From which hosts to allow unconditional access.

**Type:** `list of string`

**Default:**

```nix
[
  "localhost"
]
```

**Example:**

```nix
[
  "all"
]
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.browsed.enable`

Whether to enable the CUPS Remote Printer Discovery (browsed) daemon.

**Type:** `boolean`

**Default:**

```nix
config.services.avahi.enable
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.browsed.package`

The cups-browsed package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cups-browsed
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.browsedConf`

The contents of the configuration. file of the CUPS Browsed daemon (`cups-browsed.conf`)

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  BrowsePoll cups.example.com
''
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.browsing`

Specifies whether shared printers are advertised.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.clientConf`

The contents of the client configuration. (`client.conf`)

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ServerName server.example.com
  Encryption Never
''
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.cups-pdf.enable`

Whether to enable the cups-pdf virtual pdf printer backend. By default, this will install a single printer `pdf`. but this can be changed/extended with [`services.printing.cups-pdf.instances`](#servicesprintingcups-pdfinstances) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances`

Permits to raise one or more cups-pdf instances. Each instance is named by an attribute name, and the attribute's values control the instance' configuration.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  pdf = { };
}
```

**Example:**

```nix
{
  pdf = {
    settings = {
      Out = "\${HOME}/cups-pdf";
      UserUMask = "0033";
    };
  };
}
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.enable`

Whether to enable this cups-pdf instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.confFileText`

This will contain the contents of `cups-pdf.conf` for this instance, derived from `settings`. You can use this option to append text to the file.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.installPrinter`

Whether to enable a CUPS printer queue for this instance. The queue will be named after the instance and will use the `CUPS-PDF_opt.ppd` ppd file. If this is disabled, you need to add the queue yourself to use the instance .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.settings`

Settings for a cups-pdf instance, see the descriptions in the template config file in the cups-pdf package. The key value pairs declared here will be translated into proper key value pairs for `cups-pdf.conf`. Setting a value to `null` disables the option and removes it from the file.

**Type:** `open submodule of attribute set of (null or signed integer or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Out = "\${HOME}/cups-pdf";
  UserUMask = "0033";
}
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.settings.AnonDirName`

path for anonymously created PDF files

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
"/var/spool/cups-pdf-{instance-name}/anonymous"
```

**Example:**

```nix
"/var/lib/cups-pdf"
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.settings.Anonuser`

User for anonymous PDF creation. An empty string disables this feature.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.settings.GhostScript`

location of GhostScript binary

**Type:** `null or absolute path`

**Default:**

```nix
lib.getExe pkgs.ghostscript
```

**Example:**

```nix
${pkgs.ghostscript}/bin/ps2pdf
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.settings.Out`

output directory; `${HOME}` will be expanded to the user's home directory, `${USER}` will be expanded to the user name.

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
"/var/spool/cups-pdf-{instance-name}/users/\${USER}"
```

**Example:**

```nix
"\${HOME}/cups-pdf"
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.cups-pdf.instances.<name>.settings.Spool`

spool directory

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
"/var/spool/cups-pdf-{instance-name}/spool"
```

**Example:**

```nix
"/var/lib/cups-pdf"
```

**Declared in:** [nixos/modules/services/printing/cups-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cups-pdf.nix)

## `services.printing.defaultShared`

Specifies whether local printers are shared by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.drivers`

CUPS drivers to use. Drivers provided by CUPS, cups-filters, Ghostscript and Samba are added unconditionally. If this list contains Gutenprint (i.e. a derivation with `meta.isGutenprint = true`) the PPD files in `/var/lib/cups/ppd` will be updated automatically to avoid errors due to incompatible versions.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ gutenprint hplip splix ]
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.extraConf`

Extra contents of the configuration file of the CUPS daemon (`cupsd.conf`).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  BrowsePoll cups.example.com
  MaxCopies 42
''
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.extraFilesConf`

Extra contents of the configuration file of the CUPS daemon (`cups-files.conf`).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.listenAddresses`

A list of addresses and ports on which to listen.

**Type:** `list of string`

**Default:**

```nix
[
  "localhost:631"
]
```

**Example:**

```nix
[
  "*:631"
]
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.logLevel`

Specifies the cupsd logging verbosity.

**Type:** `string`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.openFirewall`

Whether to open the firewall for TCP ports specified in listenAddresses option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.snmpConf`

The contents of `/etc/cups/snmp.conf`. See "man cups-snmp.conf" for a complete description.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  Address @LOCAL
''
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.startWhenNeeded`

If set, CUPS is socket-activated; that is, instead of having it permanently running as a daemon, systemd will start it on the first incoming connection.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.stateless`

If set, all state directories relating to CUPS will be removed on startup of the service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.tempDir`

CUPSd temporary directory.

**Type:** `absolute path`

**Default:**

```nix
"/tmp"
```

**Example:**

```nix
"/tmp/cups"
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)

## `services.printing.webInterface`

Specifies whether the web interface is enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/printing/cupsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/cupsd.nix)
