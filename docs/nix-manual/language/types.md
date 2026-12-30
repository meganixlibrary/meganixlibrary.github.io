---
title: "Data Types"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/types.html"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Data Types"
---

# Data Types

Every value in the Nix language has one of the following types:

- [Integer](#integer)
- [Float](#float)
- [Boolean](#boolean)
- [String](#string)
- [Path](#path)
- [Null](#null)
- [Attribute set](#attribute-set)
- [List](#list)
- [Function](#function)
- [External](#external)

## Primitives

### Integer

An *integer* in the Nix language is a signed 64-bit integer.

Non-negative integers can be expressed as [integer literals](syntax.md#number). Negative integers are created with the [arithmetic negation operator](operators.md#arithmetic). The function [`builtins.isInt`](builtins/isint-e.md) can be used to determine if a value is an integer.

### Float

A *float* in the Nix language is a 64-bit [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) floating-point number.

Most non-negative floats can be expressed as [float literals](syntax.md#number). Negative floats are created with the [arithmetic negation operator](operators.md#arithmetic). The function [`builtins.isFloat`](builtins/isfloat-e.md) can be used to determine if a value is a float.

### Boolean

A *boolean* in the Nix language is one of *true* or *false*.

These values are available as attributes of [`builtins`](builtins/builtins-set.md) as [`builtins.true`](builtins/true-boolean.md) and [`builtins.false`](builtins/false-boolean.md). The function [`builtins.isBool`](builtins/isbool-e.md) can be used to determine if a value is a boolean.

### String

A *string* in the Nix language is an immutable, finite-length sequence of bytes, along with a [string context](string-context.md). Nix does not assume or support working natively with character encodings.

String values without string context can be expressed as [string literals](string-literals.md). The function [`builtins.isString`](builtins/isstring-e.md) can be used to determine if a value is a string.

### Path

A *path* in the Nix language is an immutable, finite-length sequence of bytes starting with `/`, representing a POSIX-style, canonical file system path. Path values are distinct from string values, even if they contain the same sequence of bytes. Operations that produce paths will simplify the result as the standard C function [`realpath`](https://pubs.opengroup.org/onlinepubs/9699919799/functions/realpath.html) would, except that there is no symbolic link resolution.

Paths are suitable for referring to local files, and are often preferable over strings.

- Path values do not contain trailing or duplicate slashes, `.`, or `..`.
- Relative path literals are automatically resolved relative to their [base directory](../glossary.md#base-directory).
- Tooling can recognize path literals and provide additional features, such as autocompletion, refactoring automation and jump-to-file.

A file is not required to exist at a given path in order for that path value to be valid, but a path that is converted to a string with [string interpolation](string-interpolation.md#interpolated-expression) or [string-and-path concatenation](operators.md#string-and-path-concatenation) must resolve to a readable file or directory which will be copied into the Nix store. For instance, evaluating `"${./foo.txt}"` will cause `foo.txt` from the same directory to be copied into the Nix store and result in the string `"/nix/store/<hash>-foo.txt"`. Operations such as [`import`](builtins/import-path.md) can also expect a path to resolve to a readable file or directory.

> **Note:** The Nix language assumes that all input files will remain *unchanged* while evaluating a Nix expression. For example, assume you used a file path in an interpolated string during a `nix repl` session. Later in the same session, after having changed the file contents, evaluating the interpolated string with the file path again might not return a new [store path](../store/store-path.md), since Nix might not re-read the file contents. Use `:r` to reset the repl as needed.

Path values can be expressed as [path literals](syntax.md#path). The function [`builtins.isPath`](builtins/ispath-e.md) can be used to determine if a value is a path.

### Null

There is a single value of type *null* in the Nix language.

This value is available as an attribute on the [`builtins`](builtins/builtins-set.md) attribute set as [`builtins.null`](builtins/null-null.md).

## Compound values

### Attribute set

An attribute set can be constructed with an [attribute set literal](syntax.md#attribute-set). The function [`builtins.isAttrs`](builtins/isattrs-e.md) can be used to determine if a value is an attribute set.

### List

A list can be constructed with a [list literal](syntax.md#list). The function [`builtins.isList`](builtins/islist-e.md) can be used to determine if a value is a list.

## Function

A function can be constructed with a [function expression](syntax.md#functions). The function [`builtins.isFunction`](builtins/isfunction-e.md) can be used to determine if a value is a function.

## External

An *external* value is an opaque value created by a Nix [plugin](../command-ref/conf-file/available-settings/plugin-files.md). Such a value can be substituted in Nix expressions but only created and used by plugin code.
