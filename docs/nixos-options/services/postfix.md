---
title: "services.postfix"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postfix"
license: "MIT"
options: 54
---

# services.postfix

## `services.postfix.enable`

Whether to run the Postfix mail server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.enableHeaderChecks`

Whether to enable postfix header checks

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.enableSmtp`

Whether to enable the `smtp` service configured in the master.cf.

This service listens for plain text SMTP connections on port 25 and supports explicit TLS via StartTLS.

It is the primary port used by SMTP servers to exchange mail.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.enableSubmission`

Whether to enable the `submission` service configured in master.cf.

This service listens for plain text SMTP connections on port 587 and supports explicit TLS via StartTLS.

It is a way for clients to login and submit mails after an inband connection upgrade using StartTLS.

> **Warning:** [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314) discourages the use of explicit TLS for mail submissionn.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.enableSubmissions`

Whether to enable the `submissions` service configured in master.cf.

This service listen for implicit TLS connections on port 465.

> **Note:** Per [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314) implicit TLS is recommended for mail submission.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.package`

The postfix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.postfix
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.aliasFiles`

Aliases' tables to be compiled and placed into /var/lib/postfix/conf.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.aliasMapType`

The format the alias map should have. Use regexp if you want to use regular expressions.

**Type:** `one of "hash", "regexp", "pcre"`

**Default:**

```nix
"hash"
```

**Example:**

```nix
"regexp"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.canonical`

Entries for the `canonical(5)` table.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.dnsBlacklistOverrides`

contents of check_client_access for overriding dnsBlacklists

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.dnsBlacklists`

dns blacklist servers to use with smtpd_client_restrictions

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.extraAliases`

Additional entries to put verbatim into aliases file, cf. man-page `aliases(8)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.extraHeaderChecks`

Extra lines to /etc/postfix/header_checks file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"/^X-Spam-Flag:/ REDIRECT spam@example.com"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.extraMasterConf`

Extra lines to append to the generated master.cf file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"submission inet n - n - - smtpd"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.group`

What to call the Postfix group (must be used only for postfix).

**Type:** `string`

**Default:**

```nix
"postfix"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.headerChecks`

Postfix header checks.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    action = "REDIRECT spam@example.com";
    pattern = "/^X-Spam-Flag:/";
  }
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.headerChecks.*.action`

The action to be executed when the pattern is matched

**Type:** `string`

**Default:**

```nix
"DUNNO"
```

**Example:**

```nix
"BCC mail@example.com"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.headerChecks.*.pattern`

A regexp pattern matching the header

**Type:** `string`

**Default:**

```nix
"/^.*/"
```

**Example:**

```nix
"/^X-Mailer:/"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.localRecipients`

List of accepted local users. Specify a bare username, an `"@domain.tld"` wild-card, or a complete `"user@domain.tld"` address. If set, these names end up in the local recipient map -- see the `local(8)` man-page -- and effectively replace the system user database lookup that's otherwise used by default.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.mapFiles`

Maps to be compiled and placed into /var/lib/postfix/conf.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.postmasterAlias`

Who should receive postmaster e-mail. Multiple values can be added by separating values with comma.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.rootAlias`

Who should receive root e-mail. Blank for no redirection. Multiple values can be added by separating values with comma.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.setSendmail`

Whether to set the system sendmail to postfix's.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.setgidGroup`

How to call postfix setgid group (for postdrop). Should be uniquely used group.

**Type:** `string`

**Default:**

```nix
"postdrop"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main`

The main.cf configuration file as key value set.

Null values will not be rendered.

> **Tip:** Check `postconf -d` for the default values of all settings.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or absolute path or string or list of string)`

**Example:**

```nix
{
  mail_owner = "postfix";
  smtp_tls_security_level = "may";
}
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.message_size_limit`

Maximum size of an email message in bytes.

<https://www.postfix.org/postconf.5.html#message_size_limit>

**Type:** `null or signed integer`

**Default:**

```nix
10240000
```

**Example:**

```nix
52428800
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.mydestination`

List of domain names intended for local delivery using /etc/passwd and /etc/aliases.

> **Warning:** Do not include [virtual](https://www.postfix.org/VIRTUAL_README.html) domains in this list.

<https://www.postfix.org/postconf.5.html#mydestination>

**Type:** `null or string or list of string`

**Default:**

```nix
[
  "$myhostname"
  "localhost.$mydomain"
  "localhost"
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.myhostname`

The internet hostname of this mail system.

Leave unset to default to the system hostname with the `mydomain` suffix.

<https://www.postfix.org/postconf.5.html#myhostname>

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"mail.example.com"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.mynetworks`

List of trusted remote SMTP clients, that are allowed to relay mail.

Leave unset to let Postfix populate this list based on the `mynetworks_style` setting.

<https://www.postfix.org/postconf.5.html#mynetworks>

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "127.0.0.0/8"
  "::1"
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.mynetworks_style`

The method used for generating the default value for `mynetworks`, if that option is unset.

<https://www.postfix.org/postconf.5.html#mynetworks_style>

**Type:** `null or one of "host", "subnet", "class"`

**Default:**

```nix
"host"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.recipient_delimiter`

Set of characters used as the delimiters for address extensions.

This allows creating different forwarding rules per extension.

<https://www.postfix.org/postconf.5.html#recipient_delimiter>

**Type:** `null or string`

**Default:**

```nix
""
```

**Example:**

```nix
"+"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.relay_domains`

List of domains delivered via the relay transport.

<https://www.postfix.org/postconf.5.html#relay_domains>

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "lists.example.com"
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.relayhost`

List of hosts to use for relaying outbound mail.

> **Note:** Putting the hostname in angled brackets, e.g. `[relay.example.com]`, turns off MX and SRV lookups for the hostname.

<https://www.postfix.org/postconf.5.html#relayhost>

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "[relay.example.com]:587"
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.smtp_tls_CAfile`

File containing CA certificates of root CAs trusted to sign either remote SMTP server certificates or intermediate CA certificates.

Defaults to the system CA bundle that is managed through the `security.pki` options.

<https://www.postfix.org/postconf.5.html#smtp_tls_CAfile>

**Type:** `absolute path`

**Default:**

```nix
config.security.pki.caBundle
```

**Example:**

```nix
${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.smtp_tls_security_level`

The client TLS security level.

> **Tip:** Use `dane` with a local DNSSEC validating DNS resolver enabled.

<https://www.postfix.org/postconf.5.html#smtp_tls_security_level>

**Type:** `one of "none", "may", "encrypt", "dane", "dane-only", "fingerprint", "verify", "secure"`

**Default:**

```nix
"may"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.smtpd_tls_chain_files`

List of paths to the server private keys and certificates.

> **Caution:** The order of items matters and a private key must always be followed by the corresponding certificate.

<https://www.postfix.org/postconf.5.html#smtpd_tls_chain_files>

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/var/lib/acme/mail.example.com/privkey.pem"
  "/var/lib/acme/mail.example.com/fullchain.pem"
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.main.smtpd_tls_security_level`

The server TLS security level. Enable TLS by configuring at least `may`.

<https://www.postfix.org/postconf.5.html#smtpd_tls_security_level>

**Type:** `one of "none", "may", "encrypt"`

**Default:**

```nix
if config.services.postfix.settings.main.smtpd_tls_chain_files != [ ] then "may" else "none"
```

**Example:**

```nix
"may"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master`

The `master.cf` configuration file as an attribute set of service defitions

> **Tip:** Check <https://www.postfix.org/master.5.html> for possible settings.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  submission = {
    args = [
      "-o"
      "smtpd_tls_security_level=encrypt"
    ];
    type = "inet";
  };
}
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.args`

Arguments to pass to the `command`. There is no shell processing involved and shell syntax is passed verbatim to the process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-o"
  "smtp_helo_timeout=5"
]
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.chroot`

Whether the service is chrooted to have only access to the `services.postfix.queueDir` and the closure of store paths specified by the `program` option.

**Type:** `boolean`

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.command`

A program name specifying a Postfix service/daemon process. By default it's the attribute `name`.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"smtpd"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.maxproc`

The maximum number of processes to spawn for this service. If the value is `0` it doesn't have any limit. If `null` is given it uses the postfix default of `100`.

**Type:** `signed integer`

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.name`

The name of the service to run. Defaults to the attribute set key.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"smtp"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.private`

Whether the service's sockets and storage directory is restricted to be only available via the mail system. If `null` is given it uses the postfix default `true`.

**Type:** `boolean`

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.privileged`

**Type:** `boolean`

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.type`

The type of the service

**Type:** `one of "inet", "unix", "unix-dgram", "fifo", "pass"`

**Default:**

```nix
"unix"
```

**Example:**

```nix
"inet"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.wakeup`

Automatically wake up the service after the specified number of seconds. If `0` is given, never wake the service up.

**Type:** `signed integer`

**Example:**

```nix
60
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.settings.master.<name>.wakeupUnusedComponent`

If set to `false` the component will only be woken up if it is used. This is equivalent to postfix' notion of adding a question mark behind the wakeup time in `master.cf`

**Type:** `boolean`

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.submissionOptions`

Options for the submission config in master.cf

**Type:** `attribute set of string`

**Default:**

```nix
{
  milter_macro_daemon_name = "ORIGINATING";
  smtpd_client_restrictions = "permit_sasl_authenticated,reject";
  smtpd_sasl_auth_enable = "yes";
  smtpd_tls_security_level = "encrypt";
}
```

**Example:**

```nix
{
  milter_macro_daemon_name = "ORIGINATING";
  smtpd_client_restrictions = "permit_sasl_authenticated,reject";
  smtpd_sasl_auth_enable = "yes";
  smtpd_sasl_type = "dovecot";
  smtpd_tls_security_level = "encrypt";
}
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.submissionsOptions`

Options for the submission config via smtps in master.cf.

smtpd_tls_wrappermode with value "yes" will be added automatically.

**Type:** `attribute set of string`

**Default:**

```nix
{
  milter_macro_daemon_name = "ORIGINATING";
  smtpd_client_restrictions = "permit_sasl_authenticated,reject";
  smtpd_sasl_auth_enable = "yes";
}
```

**Example:**

```nix
{
  milter_macro_daemon_name = "ORIGINATING";
  smtpd_client_restrictions = "permit_sasl_authenticated,reject";
  smtpd_sasl_auth_enable = "yes";
  smtpd_sasl_type = "dovecot";
}
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.transport`

Entries for the transport map, cf. man-page `transport(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.user`

What to call the Postfix user (must be used only for postfix).

**Type:** `string`

**Default:**

```nix
"postfix"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.virtual`

Entries for the virtual alias map, cf. man-page `virtual(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)

## `services.postfix.virtualMapType`

What type of virtual alias map file to use. Use `"regexp"` for regular expressions.

**Type:** `one of "hash", "regexp", "pcre"`

**Default:**

```nix
"hash"
```

**Declared in:** [nixos/modules/services/mail/postfix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix.nix)
