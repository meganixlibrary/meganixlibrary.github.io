---
title: "services.invoiceplane"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.invoiceplane"
license: "MIT"
options: 17
---

# services.invoiceplane

## `services.invoiceplane`

InvoicePlane configuration.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites`

Specification of one or more InvoicePlane sites to serve

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.enable`

Whether to enable InvoicePlane web application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.cron.enable`

Enable cron service which periodically runs Invoiceplane tasks. Requires key taken from the administration page. Refer to <https://wiki.invoiceplane.com/en/1.0/modules/recurring-invoices> on how to configure it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.cron.key`

Cron key taken from the administration page.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"invoiceplane"
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/invoiceplane-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"invoiceplane"
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.invoiceTemplates`

List of path(s) to respective template(s) which are copied from the 'invoice_templates/pdf' directory.

> **Note:** These templates need to be packaged before use, see example.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
let
  # Let's package an example template
  template-vtdirektmarketing = pkgs.stdenv.mkDerivation {
    name = "vtdirektmarketing";
    # Download the template from a public repository
    src = pkgs.fetchgit {
      url = "https://git.project-insanity.org/onny/invoiceplane-vtdirektmarketing.git";
      sha256 = "1hh0q7wzsh8v8x03i82p6qrgbxr4v5fb05xylyrpp975l8axyg2z";
    };
    sourceRoot = ".";
    # Installing simply means copying template php file to the output directory
    installPhase = ""
      mkdir -p $out
      cp invoiceplane-vtdirektmarketing/vtdirektmarketing.php $out/
    "";
  };
# And then pass this package to the template list like this:
in [ template-vtdirektmarketing ]
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.poolConfig`

Options for the InvoicePlane PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "dynamic";
  "pm.max_children" = 32;
  "pm.max_requests" = 500;
  "pm.max_spare_servers" = 4;
  "pm.min_spare_servers" = 2;
  "pm.start_servers" = 2;
}
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.quoteTemplates`

List of path(s) to respective template(s) which are copied from the 'quote_templates/pdf' directory.

> **Note:** These templates need to be packaged before use, see example.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
let
  # Let's package an example template
  template-vtdirektmarketing = pkgs.stdenv.mkDerivation {
    name = "vtdirektmarketing";
    # Download the template from a public repository
    src = pkgs.fetchgit {
      url = "https://git.project-insanity.org/onny/invoiceplane-vtdirektmarketing.git";
      sha256 = "1hh0q7wzsh8v8x03i82p6qrgbxr4v5fb05xylyrpp975l8axyg2z";
    };
    sourceRoot = ".";
    # Installing simply means copying template php file to the output directory
    installPhase = ""
      mkdir -p $out
      cp invoiceplane-vtdirektmarketing/vtdirektmarketing.php $out/
    "";
  };
# And then pass this package to the template list like this:
in [ template-vtdirektmarketing ]
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.settings`

Structural InvoicePlane configuration. Refer to <https://github.com/InvoicePlane/InvoicePlane/blob/master/ipconfig.php.example> for details and supported values.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SETUP_COMPLETED = true;
  DISABLE_SETUP = true;
  IP_URL = "https://invoice.example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.sites.<name>.stateDir`

This directory is used for uploads of attachments and cache. The directory passed here is automatically created and permissions adjusted as required.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/invoiceplane/‹name›"
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)

## `services.invoiceplane.webserver`

Which webserver to use for virtual host management.

**Type:** `one of "caddy", "nginx"`

**Default:**

```nix
"caddy"
```

**Example:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-apps/invoiceplane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invoiceplane.nix)
