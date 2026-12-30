---
title: "services.librespeed"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.librespeed"
license: "MIT"
options: 21
---

# services.librespeed

## `services.librespeed.enable`

Whether to enable LibreSpeed server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.package`

The librespeed-rust package to use.

**Type:** `package`

**Default:**

```nix
pkgs.librespeed-rust
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.domain`

If not `null`, this will add an entry to `services.librespeed.servers` and configure librespeed to use TLS.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.downloadIPDB`

Whether to download the IP info database before starting librespeed. Disable this if you want to use the Go implementation.

**Type:** `boolean`

**Default:**

```nix
!(config.services.librespeed.secrets ? "ipinfo_api_key")
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.enable`

Enables the LibreSpeed frontend and adds a nginx virtual host if not explicitly disabled and `services.librespeed.domain` is not `null`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.contactEmail`

Email address listed in the privacy policy.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.pageTitle`

Title of the webpage.

**Type:** `string`

**Default:**

```nix
"LibreSpeed"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers`

LibreSpeed servers that should appear in the server list.

**Type:** `list of (submodule)`

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers.*.dlURL`

URL path to download test on this server. Append `.php` to the default value if the server uses the php implementation.

**Type:** `non-empty string`

**Default:**

```nix
"backend/garbage"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers.*.getIpURL`

URL path to IP lookup on this server. Append `.php` to the default value if the server uses the php implementation.

**Type:** `non-empty string`

**Default:**

```nix
"backend/getIP"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers.*.name`

Name shown in the server list.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers.*.pingURL`

URL path to latency/jitter test on this server. Append `.php` to the default value if the server uses the php implementation.

**Type:** `non-empty string`

**Default:**

```nix
"backend/empty"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers.*.server`

URL to the server. You may use `//` instead of `http://` or `https://`.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.servers.*.ulURL`

URL path to upload test on this server. Append `.php` to the default value if the server uses the php implementation.

**Type:** `non-empty string`

**Default:**

```nix
"backend/empty"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.settings`

Override default settings of the speedtest web client. See [speedtest_worker.js](https://github.com/librespeed/speedtest/blob/master/speedtest_worker.js#L39) for a list of possible values.

**Type:** `null or (open submodule of attribute set of (boolean or signed integer or string or floating point number))`

**Default:**

```nix
{
  telemetry_level = "basic";
}
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.frontend.useNginx`

Configure nginx for the LibreSpeed frontend. This will only create a virtual host for the frontend and won't proxy all requests because the reported upload and download speeds are inaccurate if proxied.

**Type:** `boolean`

**Default:**

```nix
config.services.librespeed.domain != null
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.secrets`

Attribute set of filesystem paths. The contents of the specified paths will be read at service start time and merged with the attributes provided in `settings`.

**Type:** `null or (attribute set of absolute path not in the Nix store)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.settings`

LibreSpeed configuration written as Nix expression. All values set to `null` will be excluded from the evaluated config. This is useful if you want to omit certain defaults when using a different LibreSpeed implementation.

See [github.com/librespeed](https://github.com/librespeed/speedtest-rust) for configuration help.

**Type:** `null or (attribute set of (null or boolean or signed integer or string or package))`

**Default:**

```nix
{
  assets_path = if (config.services.librespeed.frontend.enable && !config.services.librespeed.frontend.useNginx) then
    librespeedAssets
  else
    pkgs.writeTextDir "index.html" "";

  bind_address = "::";
  listen_port = 8989;
  base_url = "backend";
  worker_threads = "auto";

  database_type = "none";
  database_file = "/var/lib/librespeed/speedtest.sqlite";

  # librespeed-rust will fail to start if the following config parameters are omitted.
  ipinfo_api_key = "";
  stats_password = "";

  redact_ip_addresses = false;
  result_image_theme = "light";

  enable_tls = config.services.librespeed.tlsCertificate != null && config.services.librespeed.tlsKey != null;
  tls_cert_file = lib.optionalString (config.services.librespeed.tlsCertificate != null) "/run/credentials/librespeed.service/cert.pem";
  tls_key_file = lib.optionalString (config.services.librespeed.tlsKey != null) "/run/credentials/librespeed.service/key.pem";
}
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.tlsCertificate`

TLS certificate to use. Use together with `tlsKey`.

**Type:** `null or non-empty string`

**Default:**

```nix
lib.optionalString (config.services.librespeed.useACMEHost != null) "${config.security.acme.certs.${config.services.librespeed.useACMEHost}.directory}/cert.pem"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.tlsKey`

TLS private key to use. Use together with `tlsCertificate`.

**Type:** `null or non-empty string`

**Default:**

```nix
lib.optionalString (config.services.librespeed.useACMEHost != null) "${config.security.acme.certs.${config.services.librespeed.useACMEHost}.directory}/key.pem"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)

## `services.librespeed.useACMEHost`

Use a certificate generated by the NixOS ACME module for the given host. Note that this will not generate a new certificate - you will need to do so with `security.acme.certs`.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"speed.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/librespeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librespeed.nix)
