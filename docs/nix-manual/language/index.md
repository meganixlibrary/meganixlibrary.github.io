---
title: "Nix Language"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/index.html"
license: "LGPL-2.1-or-later"
nav: "Nix Language"
---

# Nix Language

The Nix language is designed for conveniently creating and composing [derivations](../glossary.md#derivation) – precise descriptions of how contents of existing files are used to derive new files.

> **Tip:** These pages are written as a reference. If you are learning Nix, nix.dev has a good [introduction to the Nix language](https://nix.dev/tutorials/nix-language).

The language is:

- *domain-specific*

  The Nix language is purpose-built for working with text files. Its most characteristic features are:

  - [File system path primitives](types.md#path), for accessing source files
  - [Indented strings](string-literals.md) and [string interpolation](string-interpolation.md), for creating file contents
  - [Strings with contexts](string-context.md), for transparently linking files

  It comes with [built-in functions](builtins.md) to integrate with the [Nix store](../store/index.md), which manages files and enables [realising](../glossary.md#realise-realisation) derivations declared in the Nix language.

- *declarative*

  There is no notion of executing sequential steps. Dependencies between operations are established only through data.

- *pure*

  Values cannot change during computation. Functions always produce the same output if their input does not change.

- *functional*

  Functions are like any other value. Functions can be assigned to names, taken as arguments, or returned by functions.

- *lazy*

  Values are only computed when they are needed.

- *dynamically typed*

  Type errors are only detected when expressions are evaluated.

## Overview

This is an incomplete overview of language features, by example.

- *Basic values ([primitives](types.md#primitives))*

- **Example:** `"hello world"`

  **Description:** A [string](types.md#string)

- **Example:**

  ```
  ''
    multi
     line
      string
  ''
  ```

  **Description:** A multi-line string. Strips common prefixed whitespace. Evaluates to `"multi\n line\n  string"`.

- **Example:** `# Explanation`

  **Description:** A [comment](syntax.md#comments).

- **Example:** `"hello ${ { a = "world"; }.a }"`

  `"1 2 ${toString 3}"`

  `"${pkgs.bash}/bin/sh"`

  **Description:** [String interpolation](string-interpolation.md) (expands to `"hello world"`, `"1 2 3"`, `"/nix/store/<hash>-bash-<version>/bin/sh"`)

- **Example:** `true`, `false`

  **Description:** [Booleans](types.md#boolean)

- **Example:** `null`

  **Description:** [Null](types.md#null) value

- **Example:** `123`

  **Description:** An [integer](types.md#integer)

- **Example:** `3.141`

  **Description:** A [floating point number](types.md#float)

- **Example:** `/etc`

  **Description:** An absolute [path](types.md#path)

- **Example:** `./foo.png`

  **Description:** A [path](types.md#path) relative to the file containing this Nix expression

- **Example:** `~/.config`

  **Description:** A home [path](types.md#path). Evaluates to the `"<user's home directory>/.config"`.

- **Example:** `<nixpkgs>`

  **Description:** A [lookup path](constructs/lookup-path.md) for Nix files. Value determined by [`$NIX_PATH` environment variable](../command-ref/env-common.md#nix_path).

- *Compound values*

- **Example:** `{ x = 1; y = 2; }`

  **Description:** An [attribute set](types.md#attribute-set) with attributes named `x` and `y`

- **Example:** `{ foo.bar = 1; }`

  **Description:** A nested set, equivalent to `{ foo = { bar = 1; }; }`

- **Example:** `rec { x = "foo"; y = x + "bar"; }`

  **Description:** A [recursive set](syntax.md#recursive-sets), equivalent to `{ x = "foo"; y = "foobar"; }`.

- **Example:** `[ "foo" "bar" "baz" ]`

  `[ 1 2 3 ]`

  `[ (f 1) { a = 1; b = 2; } [ "c" ] ]`

  **Description:** [Lists](types.md#list) with three elements.

- *Operators*

- **Example:** `"foo" + "bar"`

  **Description:** String concatenation

- **Example:** `1 + 2`

  **Description:** Integer addition

- **Example:** `"foo" == "f" + "oo"`

  **Description:** Equality test (evaluates to `true`)

- **Example:** `"foo" != "bar"`

  **Description:** Inequality test (evaluates to `true`)

- **Example:** `!true`

  **Description:** Boolean negation

- **Example:** `{ x = 1; y = 2; }.x`

  **Description:** [Attribute selection](types.md#attribute-set) (evaluates to `1`)

- **Example:** `{ x = 1; y = 2; }.z or 3`

  **Description:** [Attribute selection](types.md#attribute-set) with default (evaluates to `3`)

- **Example:** `{ x = 1; y = 2; } // { z = 3; }`

  **Description:** Merge two sets (attributes in the right-hand set taking precedence)

- *Control structures*

- **Example:** `if 1 + 1 == 2 then "yes!" else "no!"`

  **Description:** [Conditional expression](syntax.md#conditionals).

- **Example:** `assert 1 + 1 == 2; "yes!"`

  **Description:** [Assertion](syntax.md#assertions) check (evaluates to `"yes!"`).

- **Example:** `let x = "foo"; y = "bar"; in x + y`

  **Description:** Variable definition. See [`let`-expressions](syntax.md#let-expressions).

- **Example:** `with builtins; head [ 1 2 3 ]`

  **Description:** Add all attributes from the given set to the scope (evaluates to `1`).

  See [`with`-expressions](syntax.md#with-expressions) for details and shadowing caveats.

- **Example:** `inherit pkgs src;`

  **Description:** Adds the variables to the current scope (attribute set or `let` binding). Desugars to `pkgs = pkgs; src = src;`. See [Inheriting attributes](syntax.md#inheriting-attributes).

- **Example:** `inherit (pkgs) lib stdenv;`

  **Description:** Adds the attributes, from the attribute set in parentheses, to the current scope (attribute set or `let` binding). Desugars to `lib = pkgs.lib; stdenv = pkgs.stdenv;`. See [Inheriting attributes](syntax.md#inheriting-attributes).

- *[Functions](syntax.md#functions) (lambdas)*

- **Example:** `x: x + 1`

  **Description:** A [function](syntax.md#functions) that expects an integer and returns it increased by 1.

- **Example:** `x: y: x + y`

  **Description:** Curried [function](syntax.md#functions), equivalent to `x: (y: x + y)`. Can be used like a function that takes two arguments and returns their sum.

- **Example:** `(x: x + 1) 100`

  **Description:** A [function](syntax.md#functions) call (evaluates to 101)

- **Example:** `let inc = x: x + 1; in inc (inc (inc 100))`

  **Description:** A [function](syntax.md#functions) bound to a variable and subsequently called by name (evaluates to 103)

- **Example:** `{ x, y }: x + y`

  **Description:** A [function](syntax.md#functions) that expects a set with required attributes `x` and `y` and concatenates them

- **Example:** `{ x, y ? "bar" }: x + y`

  **Description:** A [function](syntax.md#functions) that expects a set with required attribute `x` and optional `y`, using `"bar"` as default value for `y`

- **Example:** `{ x, y, ... }: x + y`

  **Description:** A [function](syntax.md#functions) that expects a set with required attributes `x` and `y` and ignores any other attributes

- **Example:** `{ x, y } @ args: x + y`

  `args @ { x, y }: x + y`

  **Description:** A [function](syntax.md#functions) that expects a set with required attributes `x` and `y`, and binds the whole set to `args`

- *Built-in functions*

- **Example:** `import ./foo.nix`

  **Description:** Load and return Nix expression in given file. See [import](builtins/import-path.md).

- **Example:** `map (x: x + x) [ 1 2 3 ]`

  **Description:** Apply a function to every element of a list (evaluates to `[ 2 4 6 ]`). See [`map`](builtins/map-f-list.md).
