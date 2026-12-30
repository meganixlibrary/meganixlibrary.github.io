---
title: "vdirsyncer"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/vdirsyncer.html"
license: "MIT"
options: 22
---

# vdirsyncer

## `vdirsyncer.enable`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.auth`

Authentication settings. The default is `basic`.

**Type:** `null or one of "basic", "digest", "guess"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.authCert`

Either a path to a certificate with a client certificate and the key or a list of paths to the files with them.

**Type:** `null or string or list of string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.clientIdCommand`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.clientSecretCommand`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.collections`

The collections to synchronize between the storages.

**Type:** `null or (list of (string or list of string))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.conflictResolution`

What to do in case of a conflict between the storages. Either `remote wins` or `local wins` or a list that contains a command to run. By default, an error message is printed.

**Type:** `null or one of "remote wins", "local wins" or list of string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.itemTypes`

Kinds of items to show. The default is to show everything. This depends on particular features of the server, the results are not validated.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.localReadOnly`

Whether vdirsyncer should treat the local storage as read-only.

Changes that cannot be written to the local storage are handled according to the value of the `partialSync` option.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.metadata`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.partialSync`

What should happen if synchronization in one direction is impossible due to one storage being read-only. Defaults to `revert`.

See <https://vdirsyncer.pimutils.org/en/stable/config.html#pair-section> for more information.

**Type:** `null or one of "revert", "error", "ignore"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.postHook`

Command to call for each item creation and modification. The command will be called with the path of the new/updated file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.timeRange`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.timeRange.end`

End of time range to show.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.timeRange.start`

Start of time range to show.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.tokenFile`

A file path where access tokens are stored.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.urlCommand`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.useVcard4`

Specifies whether vdirsyncer should request vCards in version 4.0. If unset or set to `false` then vdirsyncer will default to version 3.0.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.userAgent`

The user agent to report to the server. Defaults to `vdirsyncer`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.userNameCommand`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.verify`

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

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)

## `vdirsyncer.verifyFingerprint`

Optional. SHA1 or MD5 fingerprint of the expected server certificate.

See <https://vdirsyncer.pimutils.org/en/stable/ssl-tutorial.html#ssl-tutorial> for more information.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/vdirsyncer/accounts.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer/accounts.nix)
