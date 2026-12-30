---
title: "accounts.calendar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.calendar.accounts"
license: "MIT"
options: 56
---

# accounts.calendar

## `accounts.calendar.accounts`

List of calendars.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix), [home-manager/modules/programs/qcal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qcal.nix), [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.enable`

Whether to enable khal access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.addresses`

Email addresses to be associated with this account. Used to check the participation status ("PARTSTAT"), refer to khal documentation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.color`

Color in which events in this calendar are displayed. For instance 'light green' or an RGB color '#ff0000'

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"light green"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.glob`

The glob expansion to be searched for events or birthdays when type is set to discover.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.priority`

Priority of a calendar used for coloring (calendar with highest priority is preferred).

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.readOnly`

Keep khal from making any changes to this account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.khal.type`

Either a single calendar (calendar which is the default) or a directory with multiple calendars (discover).

**Type:** `one of "calendar", "discover"`

**Default:**

```nix
"calendar"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.local`

Local configuration for the calendar.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.local.encoding`

File encoding for items, both content and file name. Defaults to UTF-8.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.local.fileExt`

The file extension to use.

**Type:** `null or string`

**Default:**

```nix
".ics"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.local.path`

The path of the storage.

**Type:** `string`

**Default:**

```nix
‹accounts.calendar.basePath›/‹name›
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.local.type`

The type of the storage.

**Type:** `one of "filesystem", "singlefile"`

**Default:**

```nix
"filesystem"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.name`

Unique identifier of the calendar. This is set to the attribute name of the calendar configuration.

**Type:** `string` (read only)

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.noctalia.enable`

Add this calendar to Noctalia's settings as a local vdir account. Only filesystem calendars are supported; single-file calendars are not included.

Requires [`programs.noctalia.enable`](../programs/noctalia.md#programsnoctaliaenable) to be enabled and [`programs.noctalia.settings`](../programs/noctalia.md#programsnoctaliasettings) to be an attribute set. Generated account fields can be overridden through `programs.noctalia.settings.calendar.account`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.pimsync.enable`

Whether to enable synchronization using pimsync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.pimsync.extraLocalStorageDirectives`

Extra directives that should be added under this accounts local storage directive

**Type:** `anything`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.pimsync.extraPairDirectives`

Extra directives that should be added under this accounts pair directive

**Type:** `anything`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "collections";
    params = [
      "all"
    ];
  }
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.pimsync.extraRemoteStorageDirectives`

Extra directives that should be added under this accounts remote storage directive

**Type:** `anything`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "interval";
    params = [
      60
    ];
  }
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.primary`

Whether this is the primary account. Only one account may be set as primary.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.primaryCollection`

The primary collection of the account. Required when an account has multiple collections.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.qcal.enable`

Whether to enable qcal access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/qcal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qcal.nix)

## `accounts.calendar.accounts.<name>.qcal.settings`

Calendar entry written to `Calendars` in `$XDG_CONFIG_HOME/qcal/config.json`. `Url`, `Username`, and `PasswordCmd` default to the account's `remote` options.

Values are written to the Nix store. Use `PasswordCmd` or `remote.passwordCommand` instead of `Password`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Url = "https://cal.example.com/work";
  PasswordCmd = "pass show calendar/work";
}
```

**Declared in:** [home-manager/modules/programs/qcal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qcal.nix)

## `accounts.calendar.accounts.<name>.remote`

Remote configuration for the calendar.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.remote.passwordCommand`

A command that prints the password to standard output.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "pass"
  "caldav"
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.remote.type`

The type of the storage.

**Type:** `one of "caldav", "http", "google_calendar"`

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.remote.url`

The URL of the storage.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.remote.userName`

User name for authentication.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.thunderbird.enable`

Whether to enable the Thunderbird mail client for this account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.calendar.accounts.<name>.thunderbird.color`

Display color of the calendar in hex

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"#dc8add"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.calendar.accounts.<name>.thunderbird.profiles`

List of Thunderbird profiles for which this account should be enabled. If this list is empty (the default), this account will be enabled for all declared profiles.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "profile1"
  "profile2"
]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.calendar.accounts.<name>.thunderbird.readOnly`

Mark calendar as read only

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.calendar.accounts.<name>.thunderbird.settings`

Extra settings to add to this Thunderbird calendar configuration. The `id` given as argument is an automatically generated account identifier.

**Type:** `function that evaluates to a(n) attribute set of (boolean or signed integer or string)`

**Default:**

```nix
_: { }
```

**Example:**

```nix
id: {
  "calendar.registry.${id}.refreshInterval" = 5;

  # If "my-awesome-account" is the attribute name of an email account under
  # `config.accounts.email.accounts`, the below snippet links this calendar
  # account to "my-awesome-account".

  "calendar.registry.${id}.imip.identity.key" =
    "id_${builtins.hashString "sha256" "my-awesome-account"}";
};
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.enable`

Whether to enable synchronization using vdirsyncer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.auth`

Authentication settings. The default is `basic`.

**Type:** `null or one of "basic", "digest", "guess"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.authCert`

Either a path to a certificate with a client certificate and the key or a list of paths to the files with them.

**Type:** `null or string or list of string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.clientIdCommand`

A command that prints the OAuth credentials to standard output.

See <https://vdirsyncer.pimutils.org/en/stable/config.html#google> for more information.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "pass"
  "client_id"
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.clientSecretCommand`

A command that prints the OAuth credentials to standard output.

See <https://vdirsyncer.pimutils.org/en/stable/config.html#google> for more information.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "pass"
  "client_secret"
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.collections`

The collections to synchronize between the storages.

**Type:** `null or (list of (string or list of string))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.conflictResolution`

What to do in case of a conflict between the storages. Either `remote wins` or `local wins` or a list that contains a command to run. By default, an error message is printed.

**Type:** `null or one of "remote wins", "local wins" or list of string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.itemTypes`

Kinds of items to show. The default is to show everything. This depends on particular features of the server, the results are not validated.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.localReadOnly`

Whether vdirsyncer should treat the local storage as read-only.

Changes that cannot be written to the local storage are handled according to the value of the `partialSync` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.metadata`

Metadata keys that should be synchronized when vdirsyncer metasync is executed.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "color"
  "displayname"
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.partialSync`

What should happen if synchronization in one direction is impossible due to one storage being read-only. Defaults to `revert`.

See <https://vdirsyncer.pimutils.org/en/stable/config.html#pair-section> for more information.

**Type:** `null or one of "revert", "error", "ignore"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.postHook`

Command to call for each item creation and modification. The command will be called with the path of the new/updated file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.timeRange`

A time range to synchronize. start and end can be any Python expression that returns a `datetime.datetime` object.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  end = "datetime.now() + timedelta(days=365)";
  start = "datetime.now() - timedelta(days=365)";
}
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.timeRange.end`

End of time range to show.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.timeRange.start`

Start of time range to show.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.tokenFile`

A file path where access tokens are stored.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.urlCommand`

A command that prints the URL of the storage.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "~/get-url.sh"
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.useVcard4`

Specifies whether vdirsyncer should request vCards in version 4.0. If unset or set to `false` then vdirsyncer will default to version 3.0.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.userAgent`

The user agent to report to the server. Defaults to `vdirsyncer`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.userNameCommand`

A command that prints the user name to standard output.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "~/get-username.sh"
]
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.verify`

Null or path to certificate to verify SSL against

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/cert.pem"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.accounts.<name>.vdirsyncer.verifyFingerprint`

Optional. SHA1 or MD5 fingerprint of the expected server certificate.

See <https://vdirsyncer.pimutils.org/en/stable/ssl-tutorial.html#ssl-tutorial> for more information.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)

## `accounts.calendar.basePath`

The base directory in which to save calendars. May be a relative path, in which case it is relative the home directory.

**Type:** `string`

**Example:**

```nix
".calendar"
```

**Declared in:** [home-manager/modules/accounts/calendar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/calendar.nix)
