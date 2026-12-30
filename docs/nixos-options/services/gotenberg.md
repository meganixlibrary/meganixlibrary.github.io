---
title: "services.gotenberg"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gotenberg"
license: "MIT"
options: 29
---

# services.gotenberg

## `services.gotenberg.enable`

Whether to enable Gotenberg, a stateless API for PDF files.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.enableBasicAuth`

HTTP Basic Authentication.

If you set this, be sure to set `GOTENBERG_API_BASIC_AUTH_USERNAME`and `GOTENBERG_API_BASIC_AUTH_PASSWORD` in your `services.gotenberg.environmentFile` file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.package`

The gotenberg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gotenberg
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.bindIP`

Port the API listener should bind to. Set to 0.0.0.0 to listen on all available IPs.

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.bodyLimit`

Sets the max limit for `multipart/form-data` requests. Accepts values like '5M', '20G', etc.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.chromium.package`

The chromium package to use.

**Type:** `package`

**Default:**

```nix
pkgs.chromium
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.chromium.autoStart`

Automatically start Chromium when Gotenberg starts. If false, Chromium will start on the first conversion request that uses it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.chromium.disableJavascript`

Disable Javascript execution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.chromium.disableRoutes`

Disable all routes allowing Chromium-based conversion.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.chromium.maxQueueSize`

Maximum queue size for chromium-based conversions. Setting to 0 disables the limit.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.downloadFrom.allowList`

Restrict URLs accepted in the `downloadFrom` API field. Accepts a regular expression. Matching URLs bypass the private and public IP checks.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.downloadFrom.denyList`

Deny accepting URLs from these domains in the `downloadFrom` API field. Accepts a regular expression.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.downloadFrom.denyPrivateIPs`

Reject `downloadFrom` URLs resolving to private or otherwise non-public IP addresses.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.downloadFrom.denyPublicIPs`

Reject `downloadFrom` URLs resolving to public IP addresses.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.downloadFrom.disable`

Whether to disable the ability to download files for conversion from outside sources.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.downloadFrom.maxRetries`

The maximum amount of times to retry downloading a file specified with `downloadFrom`.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.environmentFile`

Environment file to load extra environment variables from.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.extraArgs`

Any extra command-line flags to pass to the Gotenberg service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.extraFontPackages`

Extra fonts to make available.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.libreoffice.package`

The libreoffice-unwrapped package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libreoffice-unwrapped
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.libreoffice.autoStart`

Automatically start LibreOffice when Gotenberg starts. If false, LibreOffice will start on the first conversion request that uses it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.libreoffice.disableRoutes`

Disable all routes allowing LibreOffice-based conversion.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.libreoffice.maxQueueSize`

Maximum queue size for LibreOffice-based conversions. Setting to 0 disables the limit.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.libreoffice.restartAfter`

Restart LibreOffice after this many conversions. Setting to 0 disables this feature.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.logLevel`

The logging level for Gotenberg.

**Type:** `one of "error", "warn", "info", "debug"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.pdf.disableRoutes`

Disable PDF processing routes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.port`

Port on which the API should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.rootPath`

Root path for the Gotenberg API.

**Type:** `string`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)

## `services.gotenberg.timeout`

Timeout for API requests.

**Type:** `null or string`

**Default:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/misc/gotenberg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gotenberg.nix)
