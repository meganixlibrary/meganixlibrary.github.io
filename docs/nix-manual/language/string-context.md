---
title: "String context"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/string-context.html"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Data Types > String context"
---

# String context

> **Note:** This is an advanced topic. The Nix language is designed to be used without the programmer consciously dealing with string contexts or even knowing what they are.

A string in the Nix language is not just a sequence of characters like strings in other languages. It is actually a pair of a sequence of characters and a *string context*. The string context is an (unordered) set of *string context elements*.

The purpose of string contexts is to collect non-string values attached to strings via [string concatenation](operators.md#string-concatenation), [string interpolation](string-interpolation.md), and similar operations. The idea is that a user can reference other files when creating text files through Nix expressions, without manually keeping track of the exact paths. Nix will ensure that the all referenced files are accessible – that all [store paths](../glossary.md#store-path) are [valid](../glossary.md#validity).

> **Note:** String contexts are *not* explicitly manipulated in idiomatic Nix language code.

String context elements come in different forms:

## deriving path

A string context element of this type is a [deriving path](../glossary.md#deriving-path). They can be either of type [constant](#deriving-path) or [output](#deriving-path), which correspond to the types of deriving paths.

- Constant string context elements

  > **Example**
  >
  > [`builtins.storePath`](builtins/storepath-path.md) creates a string with a single constant string context element:
  >
  > ```nix
  > builtins.getContext (builtins.storePath "/nix/store/ikwkxz4wwlp2g1428n7dy729cg1d9hin-hello-2.10")
  > ```
  >
  > evaluates to
  >
  > ```nix
  > {
  >   "/nix/store/ikwkxz4wwlp2g1428n7dy729cg1d9hin-hello-2.10" = {
  >     path = true;
  >   };
  > }
  > ```

- Output string context elements

  > **Example**
  >
  > The behavior of string contexts are best demonstrated with a built-in function that is still experimental: [`builtins.outputOf`](builtins/outputof-derivation-reference-output-name.md). This example will *not* work with stable Nix!
  >
  > ```nix
  > builtins.getContext
  >   (builtins.outputOf
  >     (builtins.storePath "/nix/store/fvchh9cvcr7kdla6n860hshchsba305w-hello-2.12.drv")
  >     "out")
  > ```
  >
  > evaluates to
  >
  > ```nix
  > {
  >   "/nix/store/fvchh9cvcr7kdla6n860hshchsba305w-hello-2.12.drv" = {
  >     outputs = [ "out" ];
  >   };
  > }
  > ```

## *derivation deep*

*derivation deep* is an advanced feature intended to be used with the [`exportReferencesGraph` derivation attribute](advanced-attributes.md#exportreferencesgraph). A *derivation deep* string context element is a derivation path, and refers to both its outputs and the entire build closure of that derivation: all its outputs, all the other derivations the given derivation depends on, and all the outputs of those.

> **Example**
>
> The best way to illustrate *derivation deep* string contexts is with [`builtins.addDrvOutputDependencies`](builtins/adddrvoutputdependencies-s.md). Take a regular constant string context element pointing to a derivation, and transform it into a "Derivation deep" string context element.
>
> ```nix
> builtins.getContext
>   (builtins.addDrvOutputDependencies
>     (builtins.storePath "/nix/store/fvchh9cvcr7kdla6n860hshchsba305w-hello-2.12.drv"))
> ```
>
> evaluates to
>
> ```nix
> {
>   "/nix/store/fvchh9cvcr7kdla6n860hshchsba305w-hello-2.12.drv" = {
>     allOutputs = true;
>   };
> }
> ```

## Inspecting string contexts

Most basically, [`builtins.hasContext`](builtins/hascontext-s.md) will tell whether a string has a non-empty context.

When more granular information is needed, [`builtins.getContext`](builtins/getcontext-s.md) can be used. It creates an [attribute set](types.md#attribute-set) representing the string context, which can be inspected as usual.

## Clearing string contexts

[`builtins.unsafeDiscardStringContext`](builtins/unsafediscardstringcontext-s.md) will make a copy of a string, but with an empty string context. The returned string can be used in more ways, e.g. by operators that require the string context to be empty. The requirement to explicitly discard the string context in such use cases helps ensure that string context elements are not lost by mistake. The "unsafe" marker is only there to remind that Nix normally guarantees that dependencies are tracked, whereas the returned string has lost them.

## Constructing string contexts

[`builtins.appendContext`](builtins.md) will create a copy of a string, but with additional string context elements. The context is specified explicitly by an [attribute set](types.md#attribute-set) in the format that [`builtins.hasContext`](builtins/hascontext-s.md) produces. A string with arbitrary contexts can be made like this:

1.  Create a string with the desired string context elements. (The contents of the string do not matter.)
2.  Dump its context with [`builtins.getContext`](builtins/getcontext-s.md).
3.  Combine it with a base string and repeated [`builtins.appendContext`](builtins.md) calls.
