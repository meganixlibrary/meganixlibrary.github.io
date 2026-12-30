---
title: "services.dovecot2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dovecot2"
license: "MIT"
options: 48
---

# services.dovecot2

## `services.dovecot2.enable`

Whether to enable the dovecot 2.x POP3/IMAP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.enablePAM`

Whether to enable creating a own Dovecot PAM service and configure PAM user logins.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.package`

The dovecot package to use.

**Type:** `package`

**Default:**

```nix
if versionAtLeast config.system.stateVersion "26.05" then pkgs.dovecot else pkgs.dovecot_2_3
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.configFile`

Config file used for the whole dovecot configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.createMailUser`

Whether to enable automatically creating the user given in `services.dovecot2.settings.mail_uid` and the group given in `services.dovecot2.settings.mail_gid`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.imapsieve.mailbox`

Configure Sieve filtering rules on IMAP actions

> **Note:** This option is no longer used starting from Dovecot version 2.4.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.imapsieve.mailbox.*.after`

When an IMAP event of interest occurs, this sieve script is executed after any user script respectively.

This setting each specify the location of a single sieve script. The semantics of this setting is similar to sieve_after: the specified scripts form a sequence together with the user script in which the next script is only executed when an (implicit) keep action is executed.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./report-spam.sieve
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.imapsieve.mailbox.*.before`

When an IMAP event of interest occurs, this sieve script is executed before any user script respectively.

This setting each specify the location of a single sieve script. The semantics of this setting is similar to sieve_before: the specified scripts form a sequence together with the user script in which the next script is only executed when an (implicit) keep action is executed.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./report-spam.sieve
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.imapsieve.mailbox.*.causes`

Only execute the administrator Sieve scripts for the mailbox configured with services.dovecot2.imapsieve.mailbox.\<name>.name when one of the listed IMAPSIEVE causes apply.

This has no effect on the user script, which is always executed no matter the cause.

**Type:** `list of (one of "APPEND", "COPY", "FLAG")`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "COPY"
  "APPEND"
]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.imapsieve.mailbox.*.from`

Only execute the administrator Sieve scripts for the mailbox configured with services.dovecot2.imapsieve.mailbox.\<name>.name when the message originates from the indicated mailbox.

This setting supports wildcards with a syntax compatible with the IMAP LIST command, meaning that this setting can apply to multiple or even all ("\*") mailboxes.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.imapsieve.mailbox.*.name`

This setting configures the name of a mailbox for which administrator scripts are configured.

The settings defined hereafter with matching sequence numbers apply to the mailbox named by this setting.

This setting supports wildcards with a syntax compatible with the IMAP LIST command, meaning that this setting can apply to multiple or even all ("\*") mailboxes.

**Type:** `string`

**Example:**

```nix
"Junk"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.includeFiles`

Files to include in the Dovecot config file using !include directives.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/foo/bar/extraDovecotConfig.conf"
]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.mailPlugins`

Additional entries to add to the mail_plugins variable, globally and per protocol

**Type:** `submodule`

**Default:**

```nix
{
  globally = {
    enable = [ ];
  };
  perProtocol = { };
}
```

**Example:**

```nix
{
  globally = {
    enable = [
      "acl"
    ];
  };
  perProtocol = {
    imap = {
      enable = [
        "imap_acl"
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.mailPlugins.globally`

Additional entries to add to the mail_plugins variable for all protocols

**Type:** `submodule`

**Default:**

```nix
{
  enable = [ ];
}
```

**Example:**

```nix
{
  enable = [
    "virtual"
  ];
}
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.mailPlugins.globally.enable`

mail plugins to enable as a list of strings to append to the top-level `$mail_plugins` configuration variable

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.mailPlugins.perProtocol`

Additional entries to add to the mail_plugins variable, per protocol

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  imap = [
    "imap_acl"
  ];
}
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.mailPlugins.perProtocol.<name>.enable`

mail plugins to enable as a list of strings to append to the corresponding per-protocol `$mail_plugins` configuration variable

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings`

Dovecot configuration, see <https://doc.dovecot.org/latest/core/summaries/settings.html#all-dovecot-settings> for all available options.

For information on the configuration structure, see <https://doc.dovecot.org/latest/core/settings/syntax.html>.

> **Warning:** Explicit settings in [`services.dovecot2.settings`](#servicesdovecot2settings) can silently override values set by other `services.dovecot2.*` options.

**Type:** `open submodule of attribute set of (Dovecot config value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mail_attribute = {
    "dict file" = {
      path = "%{home}/dovecot-attributes";
    };
  };
  mail_driver = "maildir";
  mail_home = "/var/vmail/%{user | domain}/%{user | username}";
  mail_path = "~/mail";
  "namespace inbox" = {
    inbox = true;
    separator = "/";
  };
  "protocol imap" = {
    mail_plugins = {
      imap_filter_sieve = true;
      imap_sieve = true;
    };
  };
  protocols = {
    imap = true;
    lmtp = true;
    submission = true;
  };
  service = [
    {
      _section = {
        name = "imap";
      };
      client_limit = 100;
      "inet_listener imap" = {
        port = 31143;
      };
      "inet_listener imaps" = {
        port = 31993;
      };
      process_min_avail = 1;
    }
    {
      _section = {
        name = "lmtp";
      };
      "unix_listener lmtp" = {
        mode = "0660";
        user = "postfix";
      };
      user = "dovemail";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.auth_mechanisms`

Here you can supply a space-separated list of the authentication mechanisms you wish to use.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#auth_mechanisms>.

**Type:** `(attribute set of boolean) or list of string`

**Default:**

```nix
[
  "plain"
  "login"
]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.base_dir`

The base directory in which Dovecot should store runtime data.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#base_dir>.

**Type:** `absolute path`

**Default:**

```nix
"/run/dovecot2"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.default_internal_group`

Define the default internal group.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#default_internal_group>.

**Type:** `string`

**Default:**

```nix
"dovecot2"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.default_internal_user`

Define the default internal user.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#default_internal_user>.

**Type:** `string`

**Default:**

```nix
"dovecot2"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.dovecot_config_version`

Dovecot configuration version. It uses the same versioning as Dovecot in general, e.g. 3.0.5. It specifies the configuration syntax, the used setting names and the expected default values.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#dovecot_config_version>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.dovecot_storage_version`

Dovecot storage file format version. It uses the same versioning as Dovecot in general, e.g. 3.0.5. It specifies the oldest Dovecot version that must be able to read files written by this Dovecot instance.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#dovecot_storage_version>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.mail_plugin_dir`

The directory in which to search for Dovecot mail plugins.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#mail_plugin_dir>.

**Type:** `absolute path`

**Default:**

```nix
"/run/current-system/sw/lib/dovecot/modules"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.maildir_copy_with_hardlinks`

If enabled, copying of a message is done with hard links whenever possible.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#maildir_copy_with_hardlinks>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."passdb pam"`

Configuration for the PAM password database.

See <https://doc.dovecot.org/latest/core/config/auth/databases/pam.html>.

**Type:** `null or (open submodule of attribute set of (Dovecot config value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."passdb pam".args`

Arguments for the passdb backend.

This option is exclusive to Dovecot 2.3.

See <https://doc.dovecot.org/2.3/configuration_manual/authentication/password_databases_passdb/#passdb-setting>.

**Type:** `null or (list of string)`

**Default:**

```nix
"if isPre24 then [ \"dovecot2\" ] else null"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."passdb pam".driver`

The driver used for this password database.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#passdb_driver>.

**Type:** `null or string`

**Default:**

```nix
if isPre24 then "pam" else null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."passdb pam".failure_show_msg`

Replace the default "Authentication failed" reply with PAM's failure.

This option is exclusive to Dovecot 2.4.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#passdb_pam_failure_show_msg>.

**Type:** `null or boolean`

**Default:**

```nix
if isPre24 then null else config.services.dovecot2.showPAMFailure
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."passdb pam".service_name`

The PAM service name to be used with the pam passdb.

This option is exclusive to Dovecot 2.4.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#passdb_pam_service_name>.

**Type:** `null or string`

**Default:**

```nix
if isPre24 then null else "dovecot2"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.plugin`

Plugin settings. This option is exclusive to Dovecot 2.3.

**Type:** `null or (open submodule of attribute set of (Dovecot config value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.plugin.sieve_extensions`

The Sieve language extensions available to users.

This option is exclusive to Dovecot 2.3.

See <https://doc.dovecot.org/2.3/settings/pigeonhole/#pigeonhole_setting-sieve_extensions>.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.plugin.sieve_global_extensions`

Which Sieve language extensions are **only** available in global scripts.

This option is exclusive to Dovecot 2.3.

See <https://doc.dovecot.org/2.3/settings/pigeonhole/#pigeonhole_setting-sieve_global_extensions>.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.plugin.sieve_pipe_bin_dir`

Points to a directory where the plugin looks for programs (shell scripts) to execute directly and pipe messages to for the *vnd.dovecot.pipe* extension.

This option is exclusive to Dovecot 2.3.

See <https://doc.dovecot.org/2.3/configuration_manual/sieve/plugins/extprograms/#configuration>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.plugin.sieve_plugins`

List of Sieve plugins to load.

This option is exclusive to Dovecot 2.3.

See <https://doc.dovecot.org/2.3/settings/pigeonhole/#pigeonhole_setting-sieve_plugins>.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.sendmail_path`

The binary to use for sending email.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#sendmail_path>.

**Type:** `absolute path`

**Default:**

```nix
"/run/wrappers/bin/sendmail"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.sieve_global_extensions`

Which Sieve language extensions are **only** available in global scripts.

This option is exclusive to Dovecot 2.4.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#sieve_global_extensions>.

**Type:** `null or (attribute set of boolean) or list of string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.sieve_pipe_bin_dir`

Points to a directory where the plugin looks for programs (shell scripts) to execute directly and pipe messages to for the *vnd.dovecot.pipe* extension.

This option is exclusive to Dovecot 2.4.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#sieve_plugins>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.sieve_plugins`

List of Sieve plugins to load.

This option is exclusive to Dovecot 2.4.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#sieve_plugins>.

**Type:** `null or (attribute set of boolean) or list of string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings.sieve_script_bin_path`

Points to the directory where the compiled binaries for this script location are stored. This directory is created automatically if possible.

This option is exclusive to Dovecot 2.4.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#sieve_script_bin_path>.

**Type:** `null or string`

**Default:**

```nix
if isPre24 || !hasPigeonhole
then null
else "/tmp/dovecot-%{user|username|lower}"
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."userdb passwd"`

Configuration for the Passwd user database.

See <https://doc.dovecot.org/latest/core/config/auth/databases/passwd.html>.

**Type:** `null or (open submodule of attribute set of (Dovecot config value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.settings."userdb passwd".driver`

The driver used for this user database.

See <https://doc.dovecot.org/latest/core/summaries/settings.html#userdb_driver>.

**Type:** `null or string`

**Default:**

```nix
if isPre24 then "passwd" else null
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.showPAMFailure`

Whether to enable showing the PAM failure message on authentication error (useful for OTPW).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.sieve.extensions`

Sieve extensions for use in user scripts

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "notify"
  "imapflags"
  "vnd.dovecot.filter"
]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.sieve.globalExtensions`

Sieve extensions for use in global scripts

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "vnd.dovecot.environment"
]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.sieve.pipeBins`

Programs available for use by the vnd.dovecot.pipe extension

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
map lib.getExe [
  (pkgs.writeShellScriptBin "learn-ham.sh" "exec ${pkgs.rspamd}/bin/rspamc learn_ham")
  (pkgs.writeShellScriptBin "learn-spam.sh" "exec ${pkgs.rspamd}/bin/rspamc learn_spam")
]
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)

## `services.dovecot2.sieve.scripts`

Sieve scripts to be executed. Key is a sequence, e.g. 'before2', 'after' etc.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/dovecot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dovecot.nix)
