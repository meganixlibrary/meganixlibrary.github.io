---
title: "accounts.contact"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.contact.accounts"
license: "MIT"
options: 53
---

# accounts.contact

## `accounts.contact.accounts`

List of contacts.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix), [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix), [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khal.enable`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khal.addresses`

Email addresses to be associated with this account. Used to check the participation status ("PARTSTAT"), refer to khal documentation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khal.collections`

VCARD collections to be searched for contact birthdays.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khal.color`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khal.priority`

Priority of a calendar used for coloring (calendar with highest priority is preferred).

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khal.readOnly`

Keep khal from making any changes to this account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.khard.enable`

Whether to enable khard access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `accounts.contact.accounts.<name>.khard.addressbooks`

If provided, each item on this list will generate an entry on khard configuration file as a separate addressbook (vdir).

This is used for hardcoding sub-directories under the local storage path (accounts.contact.accounts.\<name>.local.path) for khard. The default value will set the aforementioned path as a single vdir.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[
  ""
]
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `accounts.contact.accounts.<name>.khard.glob`

The glob expansion to be searched for contacts when type is set to discover.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `accounts.contact.accounts.<name>.khard.type`

Either a single vdir located in [`accounts.contact.accounts.<name>.local.path`](#accountscontactaccountsnamelocalpath) or multiple automatically discovered vdirs in [`accounts.contact.accounts.<name>.local.path`](#accountscontactaccountsnamelocalpath)/[`accounts.contact.accounts.<name>.khard.glob`](#accountscontactaccountsnamekhardglob).

**Type:** `one of "vdir", "discover"`

**Default:**

```nix
"vdir"
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `accounts.contact.accounts.<name>.local`

Local configuration for the contacts.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.local.encoding`

File encoding for items, both content and file name. Defaults to UTF-8.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.local.fileExt`

The file extension to use.

**Type:** `null or string`

**Default:**

```nix
".vcf"
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.local.path`

The path of the storage.

**Type:** `string`

**Default:**

```nix
‹accounts.contact.basePath›/‹name›
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.local.type`

The type of the storage.

**Type:** `one of "filesystem", "singlefile"`

**Default:**

```nix
"filesystem"
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.name`

Unique identifier of the contact account. This is set to the attribute name of the contact configuration.

**Type:** `string` (read only)

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.pimsync.enable`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.pimsync.extraLocalStorageDirectives`

Extra directives that should be added under this accounts local storage directive

**Type:** `anything`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.pimsync.extraPairDirectives`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.pimsync.extraRemoteStorageDirectives`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.remote`

Remote configuration for the contacts.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.remote.passwordCommand`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.remote.type`

The type of the storage.

**Type:** `one of "carddav", "http", "google_contacts"`

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.remote.url`

The URL of the storage.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.remote.userName`

User name for authentication.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.thunderbird.enable`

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

## `accounts.contact.accounts.<name>.thunderbird.profiles`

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

## `accounts.contact.accounts.<name>.thunderbird.settings`

Extra settings to add to this Thunderbird address book configuration. The `id` given as argument is an automatically generated account identifier.

**Type:** `function that evaluates to a(n) attribute set of (boolean or signed integer or string)`

**Default:**

```nix
_: { }
```

**Example:**

```nix
id: {
  "ldap_2.servers.contact_${id}.carddav.url" =
    "https://example.com/addressbook/";
};
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.contact.accounts.<name>.thunderbird.token`

A token is generated when adding an address book manually to Thunderbird, this can be entered here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"secret_token"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.enable`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.auth`

Authentication settings. The default is `basic`.

**Type:** `null or one of "basic", "digest", "guess"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.authCert`

Either a path to a certificate with a client certificate and the key or a list of paths to the files with them.

**Type:** `null or string or list of string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.clientIdCommand`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.clientSecretCommand`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.collections`

The collections to synchronize between the storages.

**Type:** `null or (list of (string or list of string))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.conflictResolution`

What to do in case of a conflict between the storages. Either `remote wins` or `local wins` or a list that contains a command to run. By default, an error message is printed.

**Type:** `null or one of "remote wins", "local wins" or list of string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.itemTypes`

Kinds of items to show. The default is to show everything. This depends on particular features of the server, the results are not validated.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.localReadOnly`

Whether vdirsyncer should treat the local storage as read-only.

Changes that cannot be written to the local storage are handled according to the value of the `partialSync` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.metadata`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.partialSync`

What should happen if synchronization in one direction is impossible due to one storage being read-only. Defaults to `revert`.

See <https://vdirsyncer.pimutils.org/en/stable/config.html#pair-section> for more information.

**Type:** `null or one of "revert", "error", "ignore"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.postHook`

Command to call for each item creation and modification. The command will be called with the path of the new/updated file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.timeRange`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.timeRange.end`

End of time range to show.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.timeRange.start`

Start of time range to show.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.tokenFile`

A file path where access tokens are stored.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.urlCommand`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.useVcard4`

Specifies whether vdirsyncer should request vCards in version 4.0. If unset or set to `false` then vdirsyncer will default to version 3.0.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.userAgent`

The user agent to report to the server. Defaults to `vdirsyncer`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.userNameCommand`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.verify`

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

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.accounts.<name>.vdirsyncer.verifyFingerprint`

Optional. SHA1 or MD5 fingerprint of the expected server certificate.

See <https://vdirsyncer.pimutils.org/en/stable/ssl-tutorial.html#ssl-tutorial> for more information.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)

## `accounts.contact.basePath`

The base directory in which to save contacts. May be a relative path, in which case it is relative the home directory.

**Type:** `string`

**Declared in:** [home-manager/modules/accounts/contacts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/contacts.nix)
