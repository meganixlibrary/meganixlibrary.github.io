---
title: "lib.versions"
source: "nixpkgs-lib"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-functions-library-versions"
license: "MIT"
---

# lib.versions

version string functions

## `lib.versions.major`

Get the major version string from a string.

### Inputs

- `v`

  1\. Function argument

### Type

```
major :: String -> String
```

### Examples

**Example 413. `major` usage example**

```nix
major "1.2.3"
=> "1"
```

Located at [lib/versions.nix:56](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/versions.nix#L56) in `<nixpkgs>`.

## `lib.versions.majorMinor`

Get string of the first two parts (major and minor) of a version string.

### Inputs

- `v`

  1\. Function argument

### Type

```
majorMinor :: String -> String
```

### Examples

**Example 414. `majorMinor` usage example**

```nix
majorMinor "1.2.3"
=> "1.2"
```

Located at [lib/versions.nix:141](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/versions.nix#L141) in `<nixpkgs>`.

## `lib.versions.minor`

Get the minor version string from a string.

### Inputs

- `v`

  1\. Function argument

### Type

```
minor :: String -> String
```

### Examples

**Example 415. `minor` usage example**

```nix
minor "1.2.3"
=> "2"
```

Located at [lib/versions.nix:84](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/versions.nix#L84) in `<nixpkgs>`.

## `lib.versions.pad`

Pad a version string with zeros to match the given number of components.

### Inputs

- `n`

  1\. Function argument

- `version`

  2\. Function argument

### Type

```
pad :: Int -> String -> String
```

### Examples

**Example 416. `pad` usage example**

```nix
pad 3 "1.2"
=> "1.2.0"
pad 3 "1.3-rc1"
=> "1.3.0-rc1"
pad 3 "1.2.3.4"
=> "1.2.3"
```

Located at [lib/versions.nix:177](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/versions.nix#L177) in `<nixpkgs>`.

## `lib.versions.patch`

Get the patch version string from a string.

### Inputs

- `v`

  1\. Function argument

### Type

```
patch :: String -> String
```

### Examples

**Example 417. `patch` usage example**

```nix
patch "1.2.3"
=> "3"
```

Located at [lib/versions.nix:112](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/versions.nix#L112) in `<nixpkgs>`.

## `lib.versions.splitVersion`

Break a version string into its component parts.

### Type

```
splitVersion :: String -> [String]
```

### Examples

**Example 418. `splitVersion` usage example**

```nix
splitVersion "1.2.3"
=> ["1" "2" "3"]
```

Located at [lib/versions.nix:28](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/versions.nix#L28) in `<nixpkgs>`.
