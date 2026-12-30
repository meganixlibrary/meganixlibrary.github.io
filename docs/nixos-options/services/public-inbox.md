---
title: "services.public-inbox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.public-inbox"
license: "MIT"
options: 44
---

# services.public-inbox

## `services.public-inbox.enable`

Whether to enable the public-inbox mail archiver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.package`

The public-inbox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.public-inbox
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.http.enable`

Whether to enable the public-inbox HTTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.http.args`

Command-line arguments to pass to `public-inbox-httpd(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.http.mounts`

Root paths or URLs that public-inbox will be served on. If domain parts are present, only requests to those domains will be accepted.

**Type:** `list of string`

**Default:**

```nix
[
  "/"
]
```

**Example:**

```nix
[
  "/lists/archives"
]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.http.port`

Listening port or systemd's ListenStream= entry to be used as a reverse proxy, eg. in nginx: `locations."/inbox".proxyPass = "http://unix:${config.services.public-inbox.http.port}:/inbox";` Set to null and use `systemd.sockets.public-inbox-httpd.listenStreams` if you need a more advanced listening.

**Type:** `null or string or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Example:**

```nix
"/run/public-inbox-httpd.sock"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.imap.enable`

Whether to enable the public-inbox IMAP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.imap.args`

Command-line arguments to pass to `public-inbox-imapd(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.imap.cert`

Path to TLS certificate to use for connections to `public-inbox-imapd(1)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/fullchain.pem"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.imap.key`

Path to TLS key to use for connections to `public-inbox-imapd(1)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/key.pem"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.imap.port`

Listening port. Beware that public-inbox uses well-known ports number to decide whether to enable TLS or not. Set to null and use `systemd.sockets.public-inbox-imapd.listenStreams` if you need a more advanced listening.

**Type:** `null or string or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
993
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes`

Inboxes to configure, where attribute names are inbox names.

**Type:** `attribute set of (open submodule of attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.address`

The email addresses of the public-inbox.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"example-discuss@example.org"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.coderepo`

Nicknames of a 'coderepo' section associated with the inbox.

**Type:** `list of coderepo names`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.description`

User-visible description for the repository.

**Type:** `string`

**Example:**

```nix
"user/dev discussion of public-inbox itself"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.inboxdir`

The absolute path to the directory which hosts the public-inbox.

**Type:** `string`

**Default:**

```nix
"/var/lib/public-inbox/inboxes/‹name›"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.newsgroup`

NNTP group name for the inbox.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.url`

URL where this inbox can be accessed over HTTP.

**Type:** `non-empty string`

**Example:**

```nix
"https://example.org/lists/example-discuss"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.watch`

Paths for `public-inbox-watch(1)` to monitor for new mail.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "maildir:/path/to/test.example.com.git"
]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.inboxes.<name>.watchheader`

If specified, `public-inbox-watch(1)` will only process mail containing a matching header.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"List-Id:<test@example.com>"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.mda.enable`

Whether to enable the public-inbox Mail Delivery Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.mda.args`

Command-line arguments to pass to `public-inbox-mda(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.nntp.enable`

Whether to enable the public-inbox NNTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.nntp.args`

Command-line arguments to pass to `public-inbox-nntpd(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.nntp.cert`

Path to TLS certificate to use for connections to `public-inbox-nntpd(1)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/fullchain.pem"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.nntp.key`

Path to TLS key to use for connections to `public-inbox-nntpd(1)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/key.pem"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.nntp.port`

Listening port. Beware that public-inbox uses well-known ports number to decide whether to enable TLS or not. Set to null and use `systemd.sockets.public-inbox-nntpd.listenStreams` if you need a more advanced listening.

**Type:** `null or string or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
563
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.openFirewall`

Whether to enable opening the firewall when using a port option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.path`

Additional packages to place in the path of public-inbox-mda, public-inbox-watch, etc.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ spamassassin ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.postfix.enable`

Whether to enable the integration into Postfix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings`

Settings for the [public-inbox config file](https://public-inbox.org/public-inbox-config.html).

**Type:** `open submodule of attribute set of attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys or attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.coderepo`

code repositories

**Type:** `attribute set of (open submodule of attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.coderepo.<name>.cgitUrl`

URL of a cgit instance

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.coderepo.<name>.dir`

Path to a git repository

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinbox`

public inboxes

**Type:** `open submodule of attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys or attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinbox.css`

The local path name of a CSS file for the PSGI web interface.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinbox.imapserver`

IMAP URLs to this public-inbox instance

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "imap.public-inbox.org"
]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinbox.nntpserver`

NNTP URLs to this public-inbox instance

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "nntp://news.public-inbox.org"
  "nntps://news.public-inbox.org"
]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinbox.pop3server`

POP3 URLs to this public-inbox instance

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "pop.public-inbox.org"
]
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinbox.wwwlisting`

Controls which lists (if any) are listed for when the root public-inbox URL is accessed over HTTP.

**Type:** `one of "all", "404", "match=domain"`

**Default:**

```nix
"404"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinboxmda.spamcheck`

If set to spamc, `public-inbox-watch(1)` will filter spam using SpamAssassin.

**Type:** `one of "spamc", "none"`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinboxwatch.spamcheck`

If set to spamc, `public-inbox-watch(1)` will filter spam using SpamAssassin.

**Type:** `one of "spamc", "none"`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.settings.publicinboxwatch.watchspam`

If set, mail in this maildir will be trained as spam and deleted from all watched inboxes

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"maildir:/path/to/spam"
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)

## `services.public-inbox.spamAssassinRules`

SpamAssassin configuration specific to public-inbox.

**Type:** `null or absolute path`

**Default:**

```nix
${cfg.package.sa_config}/user/.spamassassin/user_prefs
```

**Declared in:** [nixos/modules/services/mail/public-inbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/public-inbox.nix)
