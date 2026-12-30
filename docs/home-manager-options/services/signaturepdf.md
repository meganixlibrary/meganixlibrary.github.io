---
title: "services.signaturepdf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/signaturepdf.html"
license: "MIT"
options: 4
---

# services.signaturepdf

## `services.signaturepdf.enable`

Whether to enable signaturepdf; signing, organizing, editing metadatas or compressing PDFs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/signaturepdf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/signaturepdf.nix)

## `services.signaturepdf.package`

The signaturepdf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.signaturepdf
```

**Declared in:** [home-manager/modules/services/signaturepdf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/signaturepdf.nix)

## `services.signaturepdf.extraConfig`

Additional configuration optional.

**Type:** `attribute set of (string or signed integer or boolean or floating point number)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  max_file_uploads = "201";
  post_max_size = "24M";
  upload_max_filesize = "24M";
}
```

**Declared in:** [home-manager/modules/services/signaturepdf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/signaturepdf.nix)

## `services.signaturepdf.port`

The port on which the application runs

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
8081
```

**Declared in:** [home-manager/modules/services/signaturepdf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/signaturepdf.nix)
