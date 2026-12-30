---
title: "Lookup path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/constructs/lookup-path.html"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Syntax and semantics > Lookup path"
---

# Lookup path

> **Syntax**
>
> *lookup-path* = `<` *identifier* \[ `/` *identifier* \]... `>`

A lookup path is an identifier with an optional path suffix that resolves to a [path value](../types.md#path) if the identifier matches a search path entry in [`builtins.nixPath`](../builtins/nixpath-list.md). The algorithm for lookup path resolution is described in the documentation on [`builtins.findFile`](../builtins/findfile-search-path-lookup-path.md).

> **Example**
>
> ```nix
> <nixpkgs>
> ```
>
> ```
> /nix/var/nix/profiles/per-user/root/channels/nixpkgs
> ```

> **Example**
>
> ```nix
> <nixpkgs/nixos>
> ```
>
> ```
> /nix/var/nix/profiles/per-user/root/channels/nixpkgs/nixos
> ```
