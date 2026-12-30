---
title: "Build Support"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-build-support"
license: "MIT"
---

# Build Support

## `pkgs.substitute`

`pkgs.substitute` is a wrapper around [the `substitute` Bash function](../stdenv/stdenv/shell-functions-and-utilities.md#substitute-infile-outfile-subs) in the standard environment. It replaces strings in `src` as specified by the `substitutions` argument.

**Example 103. Usage of `pkgs.substitute`**

In a build script, the line:

```bash
substitute $infile $outfile --replace-fail @foo@ ${lib.getExe foopkg}
```

is equivalent to:

```nix
{
  lib,
  substitute,
  foopkg,
}:
substitute {
  src = ./sourcefile.txt;
  substitutions = [
    "--replace"
    "@foo@"
    (lib.getExe foopkg)
  ];
}
```

## `pkgs.replaceVars`

`pkgs.replaceVars <src> <replacements>` replaces all instances of `@varName@` (`@`s included) in file `src` with the respective value in the attribute set `replacements`.

**Example 104. Usage of `pkgs.replaceVars`**

If `say-goodbye.sh` contains the following:

```bash
#! @bash@/bin/bash

echo @unchanged@
@hello@/bin/hello --greeting @greeting@
```

the following derivation will make substitutions to `@bash@`, `@hello@`, and `@greeting@`:

```nix
{
  replaceVars,
  bash,
  hello,
}:
replaceVars ./say-goodbye.sh {
  inherit bash hello;
  greeting = "goodbye";
  unchanged = null;
}
```

such that `$out` will result in something like the following:

```
#! /nix/store/s30jrpgav677fpc9yvkqsib70xfmx7xi-bash-5.2p26/bin/bash

echo @unchanged@
/nix/store/566f5isbvw014h7knmzmxa5l6hshx43k-hello-2.12.1/bin/hello --greeting goodbye
```

Note that, in contrast to the old `substituteAll`, `unchanged = null` must explicitly be set. Any unreferenced `@...@` pattern in the source file will throw an error.

## `pkgs.replaceVarsWith`

`pkgs.replaceVarsWith` works the same way as [pkgs.replaceVars](build-support.md#pkgsreplacevars), but additionally allows more options.

**Example 105. Usage of `pkgs.replaceVarsWith`**

With the example file `say-goodbye.sh`, consider:

```nix
{ replaceVarsWith }:
replaceVarsWith {
  src = ./say-goodbye.sh;

  replacements = {
    inherit bash hello;
    greeting = "goodbye";
    unchanged = null;
  };

  name = "say-goodbye";
  dir = "bin";
  isExecutable = true;
  meta.mainProgram = "say-goodbye";
}
```

This will make the resulting file executable, put it in `bin/say-goodbye` and set `meta` attributes respectively.
