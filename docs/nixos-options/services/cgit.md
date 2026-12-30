---
title: "services.cgit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cgit"
license: "MIT"
options: 13
---

# services.cgit

## `services.cgit`

Configure cgit instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.enable`

Whether to enable cgit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.package`

The cgit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cgit
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.extraConfig`

These lines go to the end of cgitrc verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.gitHttpBackend.enable`

Whether to bypass cgit and use git-http-backend for HTTP clones. While this enables HTTP clones to use the more efficient smart protocol, it does not support access control via cgit's settings (e.g. the `ignore` repository setting).

If you want to disallow access to some repositories with this backend, enable `checkExportOkFiles` and set `strict-export = "git-daemon-export-ok"` in `settings`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.gitHttpBackend.checkExportOkFiles`

Whether git-http-backend should only export repositories that contain a `git-daemon-export-ok` file.

When the backend is enabled and the check is disabled all repositories can be cloned irrespective of cgit's settings (e.g. the `ignore` repository setting).

When enabled you must also configure `strict-export = "git-daemon-export-ok"` in `settings` to make cgit check for the same files.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.group`

Group to run the cgit service as.

**Type:** `string`

**Default:**

```nix
"cgit"
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.nginx.location`

Location to serve cgit under.

**Type:** `string`

**Default:**

```nix
"/"
```

**Example:**

```nix
"/git/"
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.nginx.virtualHost`

VirtualHost to serve cgit on, defaults to the attribute name.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"git.example.com"
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.repos`

cgit repository settings, see `cgitrc(5)`

**Type:** `attribute set of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  blah = {
    desc = "An example repository";
    path = "/var/lib/git/example";
  };
}
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.scanPath`

A path which will be scanned for repositories.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/git"
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.settings`

cgit configuration, see `cgitrc(5)`

**Type:** `attribute set of (boolean or signed integer or string or list of (boolean or signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  enable-follow-links = true;
  source-filter = "${pkgs.cgit}/lib/cgit/filters/syntax-highlighting.py";
}
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)

## `services.cgit.<name>.user`

User to run the cgit service as.

**Type:** `string`

**Default:**

```nix
"cgit"
```

**Declared in:** [nixos/modules/services/networking/cgit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cgit.nix)
