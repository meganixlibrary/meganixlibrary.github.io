---
title: "services.paperless"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.paperless"
license: "MIT"
options: 25
---

# services.paperless

## `services.paperless.enable`

Whether to enable Paperless-ngx.

When started, the Paperless database is automatically created if it doesn't exist and updated if the Paperless package has changed. Both tasks are achieved by running a Django migration.

A script to manage the Paperless-ngx instance (by wrapping Django's manage.py) is available as `paperless-manage`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.package`

The paperless-ngx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.paperless-ngx
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.address`

Web interface address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.configureNginx`

Whether to configure nginx as a reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.configureTika`

Whether to configure Tika and Gotenberg to process Office and e-mail files with OCR.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.consumptionDir`

Directory from which new documents are imported.

**Type:** `string`

**Default:**

```nix
"${dataDir}/consume"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.consumptionDirIsPublic`

Whether all users can write to the consumption dir.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.dataDir`

Directory to store the Paperless data.

**Type:** `string`

**Default:**

```nix
"/var/lib/paperless"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.database.createLocally`

Configure local PostgreSQL database server for Paperless.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.domain`

Domain under which paperless will be available.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"paperless.example.com"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.environmentFile`

Path to a file containing extra paperless config options in the systemd `EnvironmentFile` format. Refer to the [documentation](https://docs.paperless-ngx.com/configuration/) for config options.

This can be used to pass secrets to paperless without putting them in the Nix store.

To set a database password, point `environmentFile` at a file containing:

```
PAPERLESS_DBPASS=<pass>
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/paperless"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.exporter.enable`

Whether to enable regular automatic document exports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.exporter.directory`

Directory to store export.

**Type:** `string`

**Default:**

```nix
${config.services.paperless.dataDir}/export
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.exporter.onCalendar`

When to run the exporter. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

`null` disables the timer; allowing you to run the `paperless-exporter` service through other means.

**Type:** `null or string`

**Default:**

```nix
"01:30:00"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.exporter.settings`

Settings to pass to the document exporter as CLI arguments.

**Type:** `attribute set of anything`

**Default:**

```nix
{
  compare-checksums = true;
  delete = true;
  no-color = true;
  no-progress-bar = true;
}
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.extraPythonPackages`

Additional Python packages to add to add to Paperless-ngx' Python environment.

This is mainly used to add and automatically load Paperless-ngx Plugins as defined in <https://docs.paperless-ngx.com/development#plugin-discovery>.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
_: [ ]
```

**Example:**

```nix
with ps; [ paperless-ngx-erechnung ]
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.group`

Primary group under which Paperless runs

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise you are responsible for ensuring the group exists before the redis service starts.

**Type:** `string`

**Default:**

```nix
"paperless"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.manage`

The package derivation for the `paperless-manage` wrapper script. Useful for other modules that need to add this specific script to a service's PATH.

**Type:** `package` (read only)

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.mediaDir`

Directory to store the Paperless documents.

**Type:** `string`

**Default:**

```nix
"${dataDir}/media"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.openMPThreadingWorkaround`

Whether to enable a workaround for document classifier timeouts.

Paperless uses OpenBLAS via scikit-learn for document classification.

The default is to use threading for OpenMP but this would cause the document classifier to spin on one core seemingly indefinitely if there are large amounts of classes per classification; causing it to effectively never complete due to running into timeouts.

This sets `OMP_NUM_THREADS` to `1` in order to mitigate the issue. See https://github.com/NixOS/nixpkgs/issues/240591 for more information .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.passwordFile`

A file containing the superuser password.

A superuser is required to access the web interface. If unset, you can create a superuser manually by running `paperless-manage createsuperuser`.

The default superuser name is `admin`. To change it, set option `settings.PAPERLESS_ADMIN_USER`. WARNING: When changing the superuser name after the initial setup, the old superuser will continue to exist.

To disable login for the web interface, set the following: `settings.PAPERLESS_AUTO_LOGIN_USERNAME = "admin";`. WARNING: Only use this on a trusted system without internet access to Paperless.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/paperless-password"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.port`

Web interface port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
28981
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.settings`

Extra paperless config options.

See [the documentation](https://docs.paperless-ngx.com/configuration/) for available options.

Note that some settings such as `PAPERLESS_CONSUMER_IGNORE_PATTERN` expect JSON values. Settings declared as lists or attrsets will automatically be serialised into JSON strings for your convenience.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or string or absolute path or package or list of (boolean or floating point number or signed integer or string or absolute path or package) or attribute set of (boolean or floating point number or signed integer or string or absolute path or package))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PAPERLESS_CONSUMER_IGNORE_PATTERN = [
    ".DS_STORE/*"
    "desktop.ini"
  ];
  PAPERLESS_OCR_LANGUAGE = "deu+eng";
  PAPERLESS_OCR_USER_ARGS = {
    optimize = 1;
    pdfa_image_compression = "lossless";
  };
}
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.tesseractLanguages`

Languages to build into Tesseract. `null` includes all languages and may use binary-cached packages. Setting a smaller-than-default list reduces closure size, but means tesseract, ocrmypdf and paperless-ngx cannot be fetched from the cache and have to be built.

`eng`, `equ` and `osd` are always included.

**Type:** `null or (list of string)`

**Default:**

```nix
lib.splitString "+" config.services.paperless.settings.PAPERLESS_OCR_LANGUAGE
# or null if setting is unset
```

**Example:**

```nix
[
  "deu"
  "eng"
]
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)

## `services.paperless.user`

User under which Paperless runs

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise you are responsible for ensuring the group exists before the paperless service starts.

**Type:** `string`

**Default:**

```nix
"paperless"
```

**Declared in:** [nixos/modules/services/misc/paperless.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paperless.nix)
