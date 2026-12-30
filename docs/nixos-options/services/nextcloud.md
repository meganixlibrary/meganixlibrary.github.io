---
title: "services.nextcloud"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nextcloud"
license: "MIT"
options: 87
---

# services.nextcloud

## `services.nextcloud.enable`

Whether to enable nextcloud.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.enableImagemagick`

Whether to enable the ImageMagick module for PHP. This is used by the theming app and for generating previews of certain images (e.g. SVG and HEIF). You may want to disable it for increased security. In that case, previews will still be available for some images (e.g. JPEG and PNG). See <https://github.com/nextcloud/server/issues/13099> .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.package`

Which package to use for the Nextcloud instance.

**Type:** `package`

**Related packages:**

- [`pkgs.nextcloud33`](https://search.nixos.org/packages?show=nextcloud33&sort=relevance&query=nextcloud33)
- [`pkgs.nextcloud34`](https://search.nixos.org/packages?show=nextcloud34&sort=relevance&query=nextcloud34)
- [`pkgs.nextcloud35`](https://search.nixos.org/packages?show=nextcloud35&sort=relevance&query=nextcloud35)

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.appstoreEnable`

Allow the installation and updating of apps from the Nextcloud appstore. Enabled by default unless there are packages in [`services.nextcloud.extraApps`](#servicesnextcloudextraapps). Set this to true to force enable the store even if [`services.nextcloud.extraApps`](#servicesnextcloudextraapps) is used. Set this to false to disable the installation of apps from the global appstore. App management is always enabled regardless of this setting.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.autoUpdateApps.enable`

Run a regular auto-update of all apps installed from the Nextcloud app store.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.autoUpdateApps.startAt`

When to run the update. See `systemd.services.<name>.startAt`.

**Type:** `string or list of string`

**Default:**

```nix
"05:00:00"
```

**Example:**

```nix
"Sun 14:00:00"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.caching.apcu`

Whether to load the APCu module into PHP.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.caching.memcached`

Whether to load the Memcached module into PHP. You still need to enable Memcached in your config.php. See <https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/caching_configuration.html>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.caching.redis`

Whether to load the Redis module into PHP. You still need to enable Redis in your config.php. See <https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/caching_configuration.html>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.cli.memoryLimit`

The `memory_limit` of PHP is equal to [`services.nextcloud.maxUploadSize`](#servicesnextcloudmaxuploadsize). The value can be customized for `nextcloud-cron.service` using this option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1G"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.dbhost`

Database host (+port) or socket path. If [`services.nextcloud.database.createLocally`](#servicesnextclouddatabasecreatelocally) is true and [`services.nextcloud.config.dbtype`](#servicesnextcloudconfigdbtype) is either `pgsql` or `mysql`, defaults to the correct Unix socket instead.

**Type:** `null or string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"localhost:5000"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.dbname`

Database name.

**Type:** `null or string`

**Default:**

```nix
"nextcloud"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.dbpassFile`

The full path to a file that contains the database password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.dbtableprefix`

Table prefix in Nextcloud's database.

**Note:** since Nextcloud 20 it's not an option anymore to create a database schema with a custom table prefix. This option only exists for backwards compatibility with installations that were originally provisioned with Nextcloud \<20.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.dbtype`

Database type.

**Type:** `null or one of "sqlite", "pgsql", "mysql"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.dbuser`

Database user.

**Type:** `null or string`

**Default:**

```nix
"nextcloud"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.enable`

Whether to enable S3 object storage as primary storage.

This mounts a bucket on an Amazon S3 object storage or compatible implementation into the virtual filesystem.

Further details about this feature can be found in the [upstream documentation](https://docs.nextcloud.com/server/22/admin_manual/configuration_files/primary_storage.html) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.bucket`

The name of the S3 bucket.

**Type:** `string`

**Example:**

```nix
"nextcloud"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.hostname`

Required for some non-Amazon implementations.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.key`

The access key for the S3 bucket.

**Type:** `string`

**Example:**

```nix
"EJ39ITYZEUH5BGWDRUFY"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.port`

Required for some non-Amazon implementations.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.region`

Required for some non-Amazon implementations.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"REGION"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.secretFile`

The full path to a file that contains the access secret.

**Type:** `string`

**Example:**

```nix
"/var/nextcloud-objectstore-s3-secret"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.sseCKeyFile`

If provided this is the full path to a file that contains the key to enable [server-side encryption with customer-provided keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html) (SSE-C).

The file must contain a random 32-byte key encoded as a base64 string, e.g. generated with the command

```
openssl rand 32 | base64
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/nextcloud-objectstore-s3-sse-c-key"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.usePathStyle`

Required for some non-Amazon S3 implementations.

Ordinarily, requests will be made with `http://bucket.hostname.domain/`, but with path style enabled requests are made with `http://hostname.domain/bucket` instead.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.useSsl`

Use SSL for objectstore access.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.config.objectstore.s3.verify_bucket_exists`

Create the objectstore bucket if it does not exist.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.configureRedis`

Whether to configure Nextcloud to use the recommended Redis settings for small instances.

> **Note:** The Nextcloud system check recommends to configure either Redis or Memcache for file lock caching.

> **Note:** The `notify_push` app requires Redis to be configured. If this option is turned off, this must be configured manually.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.database.createLocally`

Whether to create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.datadir`

Nextcloud's data storage path. Will be [`services.nextcloud.home`](#servicesnextcloudhome) by default. This folder will be populated with a config.php file and a data folder which contains the state of the instance (excluding the database).";

**Type:** `string`

**Default:**

```nix
config.services.nextcloud.home
```

**Example:**

```nix
"/mnt/nextcloud-file"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.extraApps`

Extra apps to install. Should be an attrSet of appid to packages generated by fetchNextcloudApp. The appid must be identical to the "id" value in the apps appinfo/info.xml. Using this will disable the appstore to prevent Nextcloud from updating these apps (see [`services.nextcloud.appstoreEnable`](#servicesnextcloudappstoreenable)).

**Type:** `attribute set of package`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  inherit (pkgs.nextcloud31Packages.apps) mail calendar contacts;
  phonetrack = pkgs.fetchNextcloudApp {
    appName = "phonetrack";
    appVersion = "0.8.2";
    license = "agpl3Plus";
    sha512 = "f67902d1b48def9a244383a39d7bec95bb4215054963a9751f99dae9bd2f2740c02d2ef97b3b76d69a36fa95f8a9374dd049440b195f4dad2f0c4bca645de228";
    url = "https://github.com/julien-nc/phonetrack/releases/download/v0.8.2/phonetrack-0.8.2.tar.gz";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.extraAppsCheckVersionRanges`

Check the Nextcloud version falls within the declared minimum and maximum nextcloud versions of the configured extraApps.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.extraAppsEnable`

Automatically enable the apps in [`services.nextcloud.extraApps`](#servicesnextcloudextraapps) every time Nextcloud starts. If set to false, apps need to be enabled in the Nextcloud web user interface or with `nextcloud-occ app:enable`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.fastcgiTimeout`

FastCGI timeout for database connection in seconds.

**Type:** `signed integer`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.finalPackage`

Package to the finalized Nextcloud package, including all installed apps. This is automatically set by the module.

**Type:** `package` (read only)

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.home`

Storage path of nextcloud.

**Type:** `string`

**Default:**

```nix
"/var/lib/nextcloud"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.hostName`

FQDN for the nextcloud instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.https`

Use HTTPS for generated links.

Be aware that this also enables HTTP Strict Transport Security (HSTS) headers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.imaginary.enable`

Whether to enable Imaginary.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.maxUploadSize`

The upload limit for files. This changes the relevant options in php.ini and nginx if enabled.

**Type:** `string`

**Default:**

```nix
"512M"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.nginx.enableFastcgiRequestBuffering`

Whether to buffer requests against fastcgi requests. This is a workaround for `PUT` requests with the `Transfer-Encoding: chunked` header set and an unspecified `Content-Length`. Without request buffering for these requests, Nextcloud will create files with zero bytes length as described in [nextcloud/server#7995](https://github.com/nextcloud/server/issues/7995).

> **Note:** Please keep in mind that upstream suggests to not enable this as it might lead to timeouts on large files being uploaded as described in the [administrator manual](https://docs.nextcloud.com/server/latest/admin_manual/configuration_files/big_file_upload_configuration.html#nginx).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.nginx.hstsMaxAge`

Value for the `max-age` directive of the HTTP `Strict-Transport-Security` header.

See section 6.1.1 of IETF RFC 6797 for detailed information on this directive and header.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
15552000
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.notify_push.enable`

Whether to enable Notify push.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.package`

The nextcloud-notify_push package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nextcloud-notify_push
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.bendDomainToLocalhost`

Whether to add an entry to `/etc/hosts` for the configured nextcloud domain to point to `localhost` and add `localhost `to nextcloud's `trusted_proxies` config option.

This is useful when nextcloud's domain is not a static IP address and when the reverse proxy cannot be bypassed because the backend connection is done via unix socket.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.dbhost`

Database host (+port) or socket path. If [`services.nextcloud.database.createLocally`](#servicesnextclouddatabasecreatelocally) is true and [`services.nextcloud.config.dbtype`](#servicesnextcloudconfigdbtype) is either `pgsql` or `mysql`, defaults to the correct Unix socket instead.

**Type:** `null or string`

**Default:**

```nix
config.services.nextcloud.config.dbhost
```

**Example:**

```nix
"localhost:5000"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.dbname`

Database name.

**Type:** `null or string`

**Default:**

```nix
config.services.nextcloud.config.dbname
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.dbpassFile`

The full path to a file that contains the database password.

**Type:** `null or string`

**Default:**

```nix
config.services.nextcloud.config.dbpassFile
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.dbtableprefix`

Table prefix in Nextcloud's database.

**Note:** since Nextcloud 20 it's not an option anymore to create a database schema with a custom table prefix. This option only exists for backwards compatibility with installations that were originally provisioned with Nextcloud \<20.

**Type:** `null or string`

**Default:**

```nix
config.services.nextcloud.config.dbtableprefix
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.dbtype`

Database type.

**Type:** `null or one of "sqlite", "pgsql", "mysql"`

**Default:**

```nix
config.services.nextcloud.config.dbtype
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.dbuser`

Database user.

**Type:** `null or string`

**Default:**

```nix
config.services.nextcloud.config.dbuser
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.logLevel`

Log level

**Type:** `one of "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"error"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.nextcloudUrl`

Configure the nextcloud URL notify_push tries to connect to.

**Type:** `string`

**Default:**

```nix
"http${lib.optionalString config.services.nextcloud.https "s"}://${config.services.nextcloud.hostName}"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.notify_push.socketPath`

Socket path to use for notify_push

**Type:** `string`

**Default:**

```nix
"/run/nextcloud-notify_push/sock"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-notify_push.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-notify_push.nix)

## `services.nextcloud.occ`

The nextcloud-occ program preconfigured to target this Nextcloud instance.

**Type:** `package`

**Default:**

generated script

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.phpExtraExtensions`

Additional PHP extensions to use for Nextcloud. By default, only extensions necessary for a vanilla Nextcloud installation are enabled, but you may choose from the list of available extensions and add further ones. This is sometimes necessary to be able to install a certain Nextcloud app that has additional requirements.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
all: []
```

**Example:**

```nix
all: [ all.pdlib all.bz2 ]
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.phpOptions`

Options for PHP's php.ini file for nextcloud.

Please note that this option is *additive* on purpose while the attribute values inside the default are option defaults: that means that

```nix
{
  services.nextcloud.phpOptions."opcache.interned_strings_buffer" = "23";
}
```

will override the `php.ini` option `opcache.interned_strings_buffer` without discarding the rest of the defaults.

Overriding all of `phpOptions` (including `upload_max_filesize`, `post_max_size` and `memory_limit` which all point to [`services.nextcloud.maxUploadSize`](#servicesnextcloudmaxuploadsize) by default) can be done like this:

```nix
{
  services.nextcloud.phpOptions = lib.mkForce {
    /* ... */
  };
}
```

**Type:** `attribute set of (string or signed integer)`

**Default:**

```nix
{
  display_errors = "stderr";
  error_reporting = "E_ALL & ~E_DEPRECATED & ~E_STRICT";
  expose_php = "Off";
  "opcache.fast_shutdown" = "1";
  "opcache.interned_strings_buffer" = "8";
  "opcache.max_accelerated_files" = "10000";
  "opcache.memory_consumption" = "128";
  "opcache.revalidate_freq" = "1";
  "openssl.cafile" = {
    _type = "literalExpression";
    text = "config.security.pki.caBundle";
  };
  output_buffering = "0";
  short_open_tag = "Off";
}
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php84
```

**Example:**

```nix
php85
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.poolConfig`

Options for Nextcloud's PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.poolSettings`

Options for nextcloud's PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives. The above are recommended for a server with 4GiB of RAM.

It's advisable to read the [section about PHPFPM tuning in the upstream manual](https://docs.nextcloud.com/server/latest/admin_manual/installation/server_tuning.html#tune-php-fpm) and consider customizing the values.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "dynamic";
  "pm.max_children" = "120";
  "pm.max_requests" = "500";
  "pm.max_spare_servers" = "18";
  "pm.min_spare_servers" = "6";
  "pm.start_servers" = "12";
  "pm.status_path" = "/status";
}
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.secretFile`

Secret options which will be appended to Nextcloud's config.php file (written as JSON, in the same form as the [`services.nextcloud.settings`](#servicesnextcloudsettings) option), for example `{"redis":{"password":"secret"}}`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.secrets`

Secret files to read into entries in `config.php`. This uses `nix_read_secret` and LoadCredential to read the contents of the file into the entry in `config.php`.

**Type:** `attribute set of absolute path not in the Nix store`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  oidc_login_client_secret = "/run/secrets/nextcloud_oidc_secret";
}
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings`

Extra options which should be appended to Nextcloud's config.php file.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  redis = {
    host = "/run/redis/redis.sock";
    port = 0;
    dbindex = 0;
    password = "secret";
    timeout = 1.5;
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.enabledPreviewProviders`

The preview providers that should be explicitly enabled.

**Type:** `list of string`

**Default:**

```nix
[
  "OC\\Preview\\PNG"
  "OC\\Preview\\JPEG"
  "OC\\Preview\\GIF"
  "OC\\Preview\\BMP"
  "OC\\Preview\\XBitmap"
  "OC\\Preview\\Krita"
  "OC\\Preview\\WebP"
  "OC\\Preview\\MarkDown"
  "OC\\Preview\\TXT"
  "OC\\Preview\\OpenDocument"
]
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.default_phone_region`

An [ISO 3166-1](https://www.iso.org/iso-3166-country-codes.html) country code which replaces automatic phone-number detection without a country code.

As an example, with `DE` set as the default phone region, the `+49` prefix can be omitted for phone numbers.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"DE"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.log_type`

Logging backend to use. systemd automatically adds the php-systemd extensions to services.nextcloud.phpExtraExtensions. See the [nextcloud documentation](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/logging_configuration.html) for details.

**Type:** `one of "errorlog", "file", "syslog", "systemd"`

**Default:**

```nix
"syslog"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.loglevel`

Log level value between 0 (DEBUG) and 4 (FATAL).

- 0 (debug): Log all activity.

- 1 (info): Log activity such as user logins and file activities, plus warnings, errors, and fatal errors.

- 2 (warn): Log successful operations, as well as warnings of potential problems, errors and fatal errors.

- 3 (error): Log failed operations and fatal errors.

- 4 (fatal): Log only fatal errors that cause the server to stop.

**Type:** `integer between 0 and 4 (both inclusive)`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_domain`

The return address that you want to appear on emails sent by the Nextcloud server, for example `nc-admin@example.com`, substituting your own domain, of course.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_from_address`

FROM address that overrides the built-in `sharing-noreply` and `lostpassword-noreply` FROM addresses. Defaults to different FROM addresses depending on the feature.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_send_plaintext_only`

Email will be sent by default with an HTML and a plain text body. This option allows sending only plain text emails.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_sendmailmode`

For `smtp`, the sendmail binary is started with the parameter `-bs`: Use the SMTP protocol on standard input and output. For `pipe`, the binary is started with the parameters `-t`: Read message from STDIN and extract recipients.

**Type:** `one of "smtp", "pipe"`

**Default:**

```nix
"smtp"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpauth`

This depends on `mail_smtpmode`. Change this to `true` if your mail server requires authentication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpdebug`

Enable SMTP class debugging. `loglevel` will likely need to be adjusted too. [See docs](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/email_configuration.html#enabling-debug-mode).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtphost`

This depends on `mail_smtpmode`. Specify the IP address of your mail server host. This may contain multiple hosts separated by a semicolon. If you need to specify the port number, append it to the IP address separated by a colon, like this: `127.0.0.1:24`.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpmode`

Which mode to use for sending mail. If you are using local or remote SMTP, set this to `smtp`. For the `sendmail` option, you need an installed and working email system on the server, with your local `sendmail` installation. For `qmail`, the binary is /var/qmail/bin/sendmail, and it must be installed on your Unix system. Use the string null to send no mails (disable mail delivery). This can be useful if mails should be sent via APIs and rendering messages is not necessary.

**Type:** `one of "sendmail", "smtp", "qmail", "null"`

**Default:**

```nix
"smtp"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpname`

This depends on `mail_smtpauth`. Specify the username for authenticating to the SMTP server.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpport`

This depends on `mail_smtpmode`. Specify the port for sending mail.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpsecure`

This depends on `mail_smtpmode`. Specify `ssl` when you are using SSL/TLS. Any other value will be ignored. If the server advertises STARTTLS capabilities, they might be used, but they cannot be enforced by this config option.

**Type:** `one of "", "ssl"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtpstreamoptions`

This depends on `mail_smtpmode`. Array of additional streams options that will be passed to underlying Swift mailer implementation.

**Type:** `attribute set of attribute set of anything`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_smtptimeout`

This depends on `mail_smtpmode`. This sets the SMTP server timeout, in seconds. You may need to increase this if you are running an anti-malware or spam scanner.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.mail_template_class`

Replaces the default mail template layout. This can be utilized if the options to modify the mail texts with the theming app are not enough. The class must extend `\OC\Mail\EMailTemplate`

**Type:** `string`

**Default:**

```nix
"\\OC\\Mail\\EMailTemplate"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.overwriteprotocol`

Force Nextcloud to always use HTTP or HTTPS i.e. for link generation. Nextcloud uses the currently used protocol by default, but when behind a reverse-proxy, it may use `http` for everything although Nextcloud may be served via HTTPS.

**Type:** `one of "", "http", "https"`

**Default:**

```nix
""
```

**Example:**

```nix
"https"
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings."profile.enabled"`

Makes user-profiles globally available under `nextcloud.tld/u/user.name`. Even though it's enabled by default in Nextcloud, it must be explicitly enabled here because it has the side-effect that personal information is even accessible to unauthenticated users by default. By default, the following properties are set to “Show to everyone” if this flag is enabled:

- About
- Full name
- Headline
- Organisation
- Profile picture
- Role
- Twitter
- Website Only has an effect in Nextcloud 23 and later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.skeletondirectory`

The directory where the skeleton files are located. These files will be copied to the data directory of new users. Leave empty to not copy any skeleton files.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.trusted_domains`

Trusted domains, from which the nextcloud installation will be accessible. You don't need to add `services.nextcloud.hostname` here.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.settings.trusted_proxies`

Trusted proxies, to provide if the nextcloud installation is being proxied to secure against e.g. spoofing.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)

## `services.nextcloud.webfinger`

Enable this option if you plan on using the webfinger plugin. The appropriate nginx rewrite rules will be added to your configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud.nix)
