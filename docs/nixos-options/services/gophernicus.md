---
title: "services.gophernicus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gophernicus"
license: "MIT"
options: 10
---

# services.gophernicus

## `services.gophernicus.enable`

Whether to enable gophernicus, a modern gopher daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.enableDefaultRootIndex`

Whether to enable the example gophermap shipped with gophernicus as the default root index.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.enableUserDirs`

Whether to host content from `~/public_gopher` in user home directories.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.package`

The gophernicus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gophernicus
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.domain`

A DNS-resolvable domain pointing to this machine or a reverse proxy redirecting here.

**Type:** `string`

**Example:**

```nix
"gopher.example.com"
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.extraArgs`

Extra commandline arguments to pass to `gophernicus`.

See `gophernicus(8)` for available arguments.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  np = true;
  nx = true;
  u = "gopher_stuff";
  w = 80;
}
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.filters`

Executables that should be registered as preprocessing filters.

**Type:** `attribute set of path in the Nix store`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # Files with the `.txt` extension should be preprocessed with `my-filter`
  txt = pkgs.writeShellScript "my-filter" ''
    echo "To whom it may concern..."
    # First argument is the path of the file being filtered
    cat "$1"
    echo "Best regards, server owner"
  '';
  # Files with the `.php` extension should automatically be rendered by php
  php = "${pkgs.php}/bin/php";
}
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.listenStreams`

Which sockets to bind to.

See `systemd.sockets.«name».listenStreams`.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1:70"
]
```

**Example:**

```nix
[
  "/run/gophernicus/gophernicus.sock"
]
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.path`

Packages with content in `/bin` that should be available to gophernicus.

This will be provided as `PATH` to both gophermaps, cgi scripts and filters.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  coreutils
  gnused
  whoami
  bash
  php
  perl
]
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)

## `services.gophernicus.rootDir`

The directory which contains the root of your gopher content.

Note that you might want to disable [`services.gophernicus.enableDefaultRootIndex`](#servicesgophernicusenabledefaultrootindex) if you are modifying the contents of your root directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/gophernicus/gopher"
```

**Example:**

```nix
pkgs.symlinkJoin {
  name = "gophernicus-root-dir";
  paths = [
    (pkgs.writeTextDir "gophermap" ''
      iHello!

      1Misc\tmisc
    '')
    (pkgs.writeTextDir "misc/info.txt" ''
      World
    '')
  ];
}
```

**Declared in:** [nixos/modules/services/misc/gophernicus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gophernicus.nix)
