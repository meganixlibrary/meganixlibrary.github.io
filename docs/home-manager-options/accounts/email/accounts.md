---
title: "accounts.email.accounts"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.email.accounts"
license: "MIT"
options: 119
part_of: "accounts/email.md"
---

# accounts.email.accounts

**Parts of this page:**

- [accounts.email.accounts.\<name>.aerc](accounts/aerc.md): 16 options
- [accounts.email.accounts.\<name>.mbsync](accounts/mbsync.md): 19 options
- [accounts.email.accounts.\<name>.mujmap](accounts/mujmap.md): 18 options
- [accounts.email.accounts.\<name>.thunderbird](accounts/thunderbird.md): 14 options

## `accounts.email.accounts`

List of email accounts.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/himalaya/mblaze.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya/mblaze.nix), [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix), [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap), [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch), [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt), [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix), [home-manager/modules/programs/mu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mu.nix), [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp), [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix), [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync), [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze), [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix), [home-manager/modules/programs/himalaya](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya), [home-manager/modules/programs/getmail](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/getmail), [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid), [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot), [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc), [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify), [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.enable`

Whether this account is enabled. Potentially useful to allow setting email configuration globally then enabling or disabling on specific systems.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.address`

The email address of this account.

**Type:** `string matching the pattern .*@.*`

**Example:**

```nix
"jane.doe@example.org"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.aliases`

Alternative identities of this account.

**Type:** `list of (string matching the pattern .*@.* or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "webmaster@example.org"
  "admin@example.org"
]
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.alot.contactCompletion`

Contact completion configuration as expected per alot. See [alot's wiki](http://alot.readthedocs.io/en/latest/configuration/contacts_completion.html) for explanation about possible values.

**Type:** `attribute set of string`

**Default:**

```nix
{
  type = "shellcommand";
  command = "'${pkgs.notmuch}/bin/notmuch address --format=json --output=recipients  date:6M..'";
  regexp =
  "'\\[?{" + ''"name": "(?P<name>.*)", "address": "(?P<email>.+)", "name-addr": ".*"'' + "}[,\\]]?'";
  shellcommand_external_filtering = "False";
}
```

**Example:**

```nix
{
  type = "shellcommand";
  command = "abook --mutt-query";
  regexp = "'^(?P<email>[^@]+@[^\t]+)\t+(?P<name>[^\t]+)'";
  ignorecase = "True";
}
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `accounts.email.accounts.<name>.alot.extraConfig`

Extra settings to add to this Alot account configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `accounts.email.accounts.<name>.alot.sendMailCommand`

Command to send a mail. If msmtp is enabled for the account, then this is set to `msmtpq --read-envelope-from --read-recipients`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `accounts.email.accounts.<name>.astroid.enable`

Whether to enable Astroid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)

## `accounts.email.accounts.<name>.astroid.extraConfig`

Extra settings to add to this astroid account configuration.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  select_query = "";
}
```

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)

## `accounts.email.accounts.<name>.astroid.sendMailCommand`

Command to send a mail. If msmtp is enabled for the account, then this is set to `msmtpq --read-envelope-from --read-recipients`.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/astroid](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/astroid)

## `accounts.email.accounts.<name>.ews`

The EWS configuration to use for this account.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.authentication`

The authentication mechanism.

**Type:** `null or string or one of "anonymous", "apop", "clear", "cram_md5", "digest_md5", "gssapi", "login", "ntlm", "plain", "xoauth2"`

**Default:**

```nix
null
```

**Example:**

```nix
"plain"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.host`

Hostname of EWS server.

**Type:** `string`

**Example:**

```nix
"ews.example.org"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.serviceDescriptionURL`

URL to EWS service description.

**Type:** `string`

**Example:**

```nix
"https://ews.example.org/ews/exchange.asmx"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.tls`

Configuration for secure connections.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.tls.enable`

Whether to enable TLS/SSL.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.tls.certificatesFile`

Path to file containing certificate authorities that should be used to validate the connection authenticity. If `null` then the system default is used. Note, if set then the system default may still be accepted.

**Type:** `null or absolute path`

**Default:**

```nix
"config.accounts.email.certificatesFile"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.ews.tls.useStartTls`

Whether to use STARTTLS. This is discouraged and should be avoided if possible. See <https://datatracker.ietf.org/doc/html/rfc8314> for more.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.flavor`

Some email providers have peculiar behavior that require special treatment. This option is therefore intended to indicate the nature of the provider.

When this indicates a specific provider then, for example, the IMAP, SMTP, and JMAP server configuration may be set automatically.

**Type:** `one of "davmail", "fastmail.com", "gmail.com", "mailbox.org", "migadu.com", "outlook.office365.com-ews", "outlook.office365.com", "plain", "posteo.de", "purelymail.com", "runbox.com", "yandex.com"`

**Default:**

```nix
"plain"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.folders`

Standard email folders.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.folders.drafts`

Relative path of the drafts mail folder.

**Type:** `null or string`

**Default:**

```nix
"Drafts"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.folders.inbox`

Relative path of the inbox mail.

**Type:** `string`

**Default:**

```nix
"Inbox"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.folders.sent`

Relative path of the sent mail folder.

**Type:** `null or string`

**Default:**

```nix
"Sent"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.folders.trash`

Relative path of the deleted mail folder.

**Type:** `string`

**Default:**

```nix
"Trash"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.getmail.enable`

Whether to enable the getmail mail retriever for this account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/getmail](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/getmail)

## `accounts.email.accounts.<name>.getmail.destinationCommand`

Specify a command delivering the incoming mail to your maildir.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"\${pkgs.maildrop}/bin/maildrop"
```

**Declared in:** [home-manager/modules/programs/getmail](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/getmail)

## `accounts.email.accounts.<name>.getmail.mailboxes`

Mailboxes to retrieve. An empty list omits the setting, for retrievers such as POP3 that do not use mailboxes. To download all IMAP mail, use the `ALL` mailbox.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "INBOX"
  "INBOX.spam"
]
```

**Declared in:** [home-manager/modules/programs/getmail](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/getmail)

## `accounts.email.accounts.<name>.getmail.settings`

Native INI settings for this getmail account. Tuple values must be provided as raw getmail tuple syntax strings. Account connection and delivery options supply defaults that can be overridden per key.

See <https://getmail6.org/configuration.html> for available settings.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  destination = {
    arguments = "('--message-from-stdin',)";
  };
  filter-1 = {
    path = "/path/to/filter";
    type = "Filter_external";
  };
  retriever = {
    password_command = "('pass', 'show', 'mail/example')";
  };
}
```

**Declared in:** [home-manager/modules/programs/getmail](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/getmail)

## `accounts.email.accounts.<name>.gpg`

GPG configuration.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.gpg.encryptByDefault`

Encrypt outgoing messages by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.gpg.key`

The key to use as listed in `gpg --list-keys`.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.gpg.signByDefault`

Sign messages by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.himalaya.enable`

Whether to enable Himalaya CLI for this email account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/himalaya](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya)

## `accounts.email.accounts.<name>.himalaya.settings`

Himalaya CLI configuration for this email account. See <https://github.com/pimalaya/himalaya/blob/master/config.sample.toml> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/himalaya](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya)

## `accounts.email.accounts.<name>.imap`

The IMAP configuration to use for this account.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.authentication`

The authentication mechanism.

**Type:** `null or string or one of "anonymous", "apop", "clear", "cram_md5", "digest_md5", "gssapi", "login", "ntlm", "plain", "xoauth2"`

**Default:**

```nix
null
```

**Example:**

```nix
"plain"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.host`

Hostname of IMAP server.

**Type:** `string`

**Example:**

```nix
"imap.example.org"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.port`

The port on which the IMAP server listens. If `null` then the default port is used.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
993
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.tls`

Configuration for secure connections.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.tls.enable`

Whether to enable TLS/SSL.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.tls.certificatesFile`

Path to file containing certificate authorities that should be used to validate the connection authenticity. If `null` then the system default is used. Note, if set then the system default may still be accepted.

**Type:** `null or absolute path`

**Default:**

```nix
"config.accounts.email.certificatesFile"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imap.tls.useStartTls`

Whether to use STARTTLS. This is discouraged and should be avoided if possible. See <https://datatracker.ietf.org/doc/html/rfc8314> for more.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.imapnotify.enable`

Whether to enable imapnotify.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `accounts.email.accounts.<name>.imapnotify.boxes`

IMAP folders to watch.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "Inbox"
  "[Gmail]/MyLabel"
]
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `accounts.email.accounts.<name>.imapnotify.extraArgs`

Extra arguments to pass to goimapnotify.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-wait 1"
]
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `accounts.email.accounts.<name>.imapnotify.extraConfig`

Additional configuration to add for this account.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `accounts.email.accounts.<name>.imapnotify.onNotify`

Shell commands to run on any event.

**Type:** `string or attribute set of string`

**Default:**

```nix
""
```

**Example:**

```nix
"\${pkgs.isync}/bin/mbsync test-%s"
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `accounts.email.accounts.<name>.imapnotify.onNotifyPost`

Shell commands to run after onNotify event.

**Type:** `string or attribute set of string`

**Default:**

```nix
""
```

**Example:**

```nix
{
  mail = "\${pkgs.notmuch}/bin/notmuch new && \${pkgs.libnotify}/bin/notify-send 'New mail arrived'";
}
```

**Declared in:** [home-manager/modules/services/imapnotify](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/imapnotify)

## `accounts.email.accounts.<name>.jmap`

The JMAP configuration to use for this account.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.jmap.host`

Hostname of JMAP server.

If both this option and [`accounts.email.accounts.<name>.jmap.sessionUrl`](#accountsemailaccountsnamejmapsessionurl) are specified, `host` is preferred by applications when establishing a session.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"jmap.example.org"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.jmap.sessionUrl`

URL for the JMAP Session resource.

If both this option and [`accounts.email.accounts.<name>.jmap.host`](#accountsemailaccountsnamejmaphost) are specified, `host` is preferred by applications when establishing a session.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://jmap.example.org:443/.well-known/jmap"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.lieer.enable`

Whether to enable lieer Gmail synchronization for notmuch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.notmuchSetupWarning`

Warn if Notmuch is not also enabled for this account.

This can safely be disabled if `notmuch init` has been used to configure this account outside of Home Manager.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings`

Settings which are applied to `.gmailieer.json` for the account.

See the [lieer manual](https://github.com/gauteh/lieer/) for documentation of settings not explicitly covered by this module.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.drop_non_existing_label`

Allow missing labels on the Gmail side to be dropped.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.file_extension`

Extension to include in local file names, which can be useful for indexing with third-party programs.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"mbox"
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.ignore_empty_history`

Work around a Gmail API quirk where an empty change history is sometimes returned.

See this [GitHub issue](https://github.com/gauteh/lieer/issues/120) for more details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.ignore_remote_labels`

Set Gmail labels to ignore when syncing from remote labels to local tags (before translations).

**Type:** `list of string`

**Default:**

```nix
[
  "CATEGORY_FORUMS"
  "CATEGORY_PROMOTIONS"
  "CATEGORY_UPDATES"
  "CATEGORY_SOCIAL"
  "CATEGORY_PERSONAL"
]
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.ignore_tags`

Set labels to ignore when syncing from local tags to remote labels (after translations).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.local_trash_tag`

Local tag to which the remote Gmail 'TRASH' label is translated.

**Type:** `string`

**Default:**

```nix
"trash"
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.remove_local_messages`

Remove local messages that have been deleted on the remote.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.replace_slash_with_dot`

Replace '/' with '.' in Gmail labels.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.settings.timeout`

HTTP timeout in seconds. 0 means forever or system timeout.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
600
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.sync.enable`

Whether to enable lieer synchronization service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.lieer.sync.frequency`

How often to synchronize the account.

This value is passed to the systemd timer configuration as the onCalendar option. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [home-manager/modules/programs/lieer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lieer.nix)

## `accounts.email.accounts.<name>.maildir`

Maildir configuration for this account.

**Type:** `null or (submodule)`

**Default:**

```nix
{
  path = "\${name}";
}
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.maildir.path`

Path to maildir directory where mail for this account is stored. This is relative to the base maildir path.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.mblaze.enable`

Whether to enable mblaze for this email account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)

## `accounts.email.accounts.<name>.mblaze.sendMailCommand`

Command to send a mail, written to the `Sendmail:` entry of the account profile. If msmtp is enabled for the account, then this is set to `msmtpq --read-envelope-from --read-recipients`.

`mcom(1)` appends the `Sendmail-Args:` entry to it, `-t` by default, which asks for the recipients to be collected from the message headers. Set that entry through [`accounts.email.accounts.<name>.mblaze.settings`](#accountsemailaccountsnamemblazesettings) for a command that takes its arguments differently.

When left null the entry is omitted and mblaze falls back to `sendmail` from `PATH`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"msmtpq --read-envelope-from --read-recipients"
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)

## `accounts.email.accounts.<name>.mblaze.settings`

Entries added to this mblaze account profile, as documented in `mblaze-profile(5)`. An entry defined here overrides the generated one of the same name, as well as the one defined by [`programs.mblaze.settings`](../../programs/mblaze.md#programsmblazesettings).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Scan-Format = "%c%u%r %-3n %10d %17f %t %2i%s";
}
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)

## `accounts.email.accounts.<name>.meli.enable`

Whether to enable the meli mail client for this account. Requires SMTP settings..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `accounts.email.accounts.<name>.meli.mailboxAliases`

Folder display name

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  INBOX = {
    alias = "📥 Inbox";
  };
  Sent = {
    alias = "📤 Sent";
  };
}
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `accounts.email.accounts.<name>.meli.mailboxes`

Mailboxes to show in meli

**Type:** `list of string`

**Default:**

```nix
[
  "Inbox"
  "Sent"
  "Trash"
  "Drafts"
]
```

**Example:**

```nix
[
  "INBOX"
  "Sent"
  "Trash"
  "Drafts"
]
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `accounts.email.accounts.<name>.meli.settings`

Account specific meli configuration

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `accounts.email.accounts.<name>.msmtp.enable`

Whether to enable msmtp.

If enabled then it is possible to use the `--account` command line option to send a message for a given account using the `msmtp` or `msmtpq` tool. For example, `msmtp --account=private` would send using the account defined in `accounts.email.accounts.private`. If the `--account` option is not given then the primary account will be used.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp)

## `accounts.email.accounts.<name>.msmtp.extraConfig`

Extra configuration options to add to `~/.msmtprc`. See <https://marlam.de/msmtp/msmtprc.txt> for examples.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  auth = "login";
}
```

**Declared in:** [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp)

## `accounts.email.accounts.<name>.msmtp.tls.fingerprint`

Fingerprint of a trusted TLS certificate. The fingerprint can be obtained by executing `msmtp --serverinfo --tls --tls-certcheck=off`.

**Type:** `null or string matching the pattern ([[:alnum:]]{2}:)+[[:alnum:]]{2}`

**Default:**

```nix
null
```

**Example:**

```nix
"my:SH:a2:56:ha:sh"
```

**Declared in:** [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp)

## `accounts.email.accounts.<name>.mu.enable`

Whether to enable mu indexing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mu.nix)

## `accounts.email.accounts.<name>.name`

Unique identifier of the account. This is set to the attribute name of the account configuration.

**Type:** `string` (read only)

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.neomutt.enable`

Whether to enable NeoMutt.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.neomutt.extraConfig`

Extra lines to add to the folder hook for this account.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"color status cyan default"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.neomutt.extraMailboxes`

List of extra mailboxes

**Type:** `list of (string or (submodule))`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.neomutt.extraMailboxes.*.mailbox`

Name of mailbox folder to be included

**Type:** `string`

**Example:**

```nix
"Sent"
```

## `accounts.email.accounts.<name>.neomutt.extraMailboxes.*.name`

Name to display

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Junk"
```

## `accounts.email.accounts.<name>.neomutt.extraMailboxes.*.type`

Whether this mailbox is a maildir folder or an IMAP mailbox

**Type:** `null or one of "maildir", "imap"`

**Default:**

```nix
null
```

**Example:**

```nix
"imap"
```

## `accounts.email.accounts.<name>.neomutt.mailboxName`

Use a different name as mailbox name

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"==== <mailbox-name> ==="
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.neomutt.mailboxType`

Whether this account uses maildir folders or IMAP mailboxes

**Type:** `one of "maildir", "imap"`

**Default:**

```nix
"maildir"
```

**Example:**

```nix
"imap"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.neomutt.sendMailCommand`

Command to send a mail. If not set, neomutt will be in charge of sending mails.

**Type:** `null or string`

**Default:**

```nix
if config.msmtp.enable then
  "msmtpq --read-envelope-from --read-recipients"
else
  null
```

**Example:**

```nix
"msmtpq --read-envelope-from --read-recipients"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.neomutt.showDefaultMailbox`

Show the default mailbox (INBOX)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.notmuch.enable`

Whether to enable notmuch indexing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)

## `accounts.email.accounts.<name>.notmuch.neomutt.enable`

Whether to enable Notmuch support in NeoMutt.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.notmuch.neomutt.virtualMailboxes`

List of virtual mailboxes using Notmuch queries

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    name = "My INBOX";
    query = "tag:inbox";
  }
]
```

**Example:**

```nix
[
  {
    name = "My INBOX";
    query = "tag:inbox";
  }
]
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `accounts.email.accounts.<name>.notmuch.neomutt.virtualMailboxes.*.limit`

Restricts number of messages/threads in the result.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
10
```

**Declared in:** [home-manager/modules/programs/notmuch/virtual-mailbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch/virtual-mailbox.nix)

## `accounts.email.accounts.<name>.notmuch.neomutt.virtualMailboxes.*.name`

Name to display

**Type:** `string`

**Default:**

```nix
"My INBOX"
```

**Example:**

```nix
"My INBOX"
```

**Declared in:** [home-manager/modules/programs/notmuch/virtual-mailbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch/virtual-mailbox.nix)

## `accounts.email.accounts.<name>.notmuch.neomutt.virtualMailboxes.*.query`

Notmuch query

**Type:** `string`

**Default:**

```nix
"tag:inbox"
```

**Example:**

```nix
"tag:inbox"
```

**Declared in:** [home-manager/modules/programs/notmuch/virtual-mailbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch/virtual-mailbox.nix)

## `accounts.email.accounts.<name>.notmuch.neomutt.virtualMailboxes.*.type`

Reads all matching messages or whole-threads. The default is 'messages' or nm_query_type.

**Type:** `null or one of "threads", "messages"`

**Default:**

```nix
null
```

**Example:**

```nix
"threads"
```

**Declared in:** [home-manager/modules/programs/notmuch/virtual-mailbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch/virtual-mailbox.nix)

## `accounts.email.accounts.<name>.offlineimap.enable`

Whether to enable OfflineIMAP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `accounts.email.accounts.<name>.offlineimap.extraConfig.account`

Extra configuration options to add to the account section.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autorefresh = 20;
}
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `accounts.email.accounts.<name>.offlineimap.extraConfig.local`

Extra configuration options to add to the local account section.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  sync_deletes = true;
}
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `accounts.email.accounts.<name>.offlineimap.extraConfig.remote`

Extra configuration options to add to the remote account section.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  expunge = false;
  maxconnections = 2;
}
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `accounts.email.accounts.<name>.offlineimap.postSyncHookCommand`

Command to run after fetching new mails.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `accounts.email.accounts.<name>.passwordCommand`

A command, which when run writes the account password on standard output.

A string is split on literal spaces into a list of arguments; quotes and shell operators are not interpreted during this split. An argument containing spaces therefore needs the list form, for example `[ "secret-tool" "lookup" "label" "Personal mail" ]`.

Mail clients differ in how they run that list. aerc, himalaya, mbsync, msmtp, and neomutt join it with spaces and hand it to a shell, so `Personal mail` reaches those clients as two arguments. meli, mujmap, imapnotify, getmail, and offlineimap quote each argument. For a command that needs arguments with spaces across clients, wrap it in an executable and name that executable here.

**Type:** `null or string or list of string`

**Default:**

```nix
null
```

**Example:**

```nix
"secret-tool lookup email me@example.org"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.primary`

Whether this is the primary account. Only one account may be set as primary.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.realName`

Name displayed when sending mails.

**Type:** `string`

**Example:**

```nix
"Jane Doe"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.signature`

Signature configuration.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.signature.command`

A command that generates a signature.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeScript "signature" "echo This is my signature"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.signature.delimiter`

The delimiter used between the document and the signature.

**Type:** `string`

**Default:**

```nix
''
  --
''
```

**Example:**

```nix
~*~*~*~*~*~*~*~*~*~*~*~
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.signature.htmlFormat`

Whether Thunderbird should interpret `text` as an HTML signature.

This maps to Thunderbird's `mail.identity.id_*.htmlSigFormat` preference. The signature content itself is still written through `mail.identity.id_*.htmlSigText`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.signature.showSignature`

Method to communicate the signature.

**Type:** `one of "append", "attach", "none"`

**Default:**

```nix
"none"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.signature.text`

Signature content.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  --
  Luke Skywalker
  May the force be with you.
''
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp`

The SMTP configuration to use for this account.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.authentication`

The authentication mechanism.

**Type:** `null or string or one of "anonymous", "apop", "clear", "cram_md5", "digest_md5", "gssapi", "login", "ntlm", "plain", "xoauth2"`

**Default:**

```nix
null
```

**Example:**

```nix
"plain"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.host`

Hostname of SMTP server.

**Type:** `string`

**Example:**

```nix
"smtp.example.org"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.port`

The port on which the SMTP server listens. If `null` then the default port is used.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
465
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.tls`

Configuration for secure connections.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.tls.enable`

Whether to enable TLS/SSL.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.tls.certificatesFile`

Path to file containing certificate authorities that should be used to validate the connection authenticity. If `null` then the system default is used. Note, if set then the system default may still be accepted.

**Type:** `null or absolute path`

**Default:**

```nix
"config.accounts.email.certificatesFile"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.smtp.tls.useStartTls`

Whether to use STARTTLS. This is discouraged and should be avoided if possible. See <https://datatracker.ietf.org/doc/html/rfc8314> for more.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.accounts.<name>.userName`

The server username of this account. This will be used as the SMTP, IMAP, and JMAP user name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)
