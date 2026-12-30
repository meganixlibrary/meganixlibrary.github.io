---
title: "services.privoxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.privoxy"
license: "MIT"
options: 11
---

# services.privoxy

## `services.privoxy.enable`

Whether to enable Privoxy, non-caching filtering proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.enableTor`

Whether to configure Privoxy to use Tor's faster SOCKS port, suitable for HTTP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.certsLifetime`

If `inspectHttps` is enabled, the time generated HTTPS certificates will be stored in a temporary directory for reuse. Once the lifetime has expired the directory will cleared and the certificate will have to be generated again, on-demand.

Depending on the traffic, you may want to reduce the lifetime to limit the disk usage, since Privoxy itself never deletes the certificates.

> **Note:** The format is that of the [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html) Age parameter.

**Type:** `tmpfiles.d(5) age format`

**Default:**

```nix
"10d"
```

**Example:**

```nix
"12h"
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.inspectHttps`

Whether to configure Privoxy to inspect HTTPS requests, meaning all encrypted traffic will be filtered as well. This works by decrypting and re-encrypting the requests using a per-domain generated certificate.

To issue per-domain certificates, Privoxy must be provided with a CA certificate, using the `ca-cert-file`, `ca-key-file` settings.

> **Warning:** The CA certificate must also be added to the system trust roots, otherwise browsers will reject all Privoxy certificates as invalid. You can do so by using the option [`security.pki.certificateFiles`](../security/pki.md#securitypkicertificatefiles).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.settings`

This option is mapped to the main Privoxy configuration file. Check out the Privoxy user manual at <https://www.privoxy.org/user-manual/config.html> for available settings and documentation.

> **Note:** Repeated settings can be represented by using a list.

**Type:**

```
open submodule of privoxy configuration type. The format consists of an attribute
set of settings. Each setting can be either a value (integer, string,
boolean or path) or a list of such values.
```

**Default:**

```nix
{ }
```

**Example:**

```nix
{ # Listen on IPv6 only
  listen-address = "[::]:8118";

  # Forward .onion requests to Tor
  forward-socks5 = ".onion localhost:9050 .";

  # Log redirects and filters
  debug = [ 128 64 ];
  # This is equivalent to writing these lines
  # in the Privoxy configuration file:
  # debug 128
  # debug 64
}
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.settings.enable-edit-actions`

Whether the web-based actions file editor may be used.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.settings.actionsfile`

List of paths to Privoxy action files. These paths may either be absolute or relative to the privoxy configuration directory.

**Type:** `list of string`

**Default:**

```nix
[
  "match-all.action"
  "default.action"
]
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.settings.filterfile`

List of paths to Privoxy filter files. These paths may either be absolute or relative to the privoxy configuration directory.

**Type:** `list of string`

**Default:**

```nix
[
  "default.filter"
]
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.settings.listen-address`

Pair of address:port the proxy server is listening to.

**Type:** `string or list of string`

**Default:**

```nix
"127.0.0.1:8118"
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.userActions`

Actions to be included in a `user.action` file. This will have a higher priority and can be used to override all other actions.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)

## `services.privoxy.userFilters`

Filters to be included in a `user.filter` file. This will have a higher priority and can be used to override all other filters definitions.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/privoxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/privoxy.nix)
