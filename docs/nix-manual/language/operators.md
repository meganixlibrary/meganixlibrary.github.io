---
title: "Operators"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/operators.html"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Operators"
---

# Operators

| Name | Syntax | Associativity | Precedence |
|----|----|----|----|
| [Attribute selection](#attribute-selection) | *attrset* `.` *attrpath* \[ `or` *expr* \] | none | 1 |
| [Function application](#function-application) | *func* *expr* | left | 2 |
| [Arithmetic negation](#arithmetic) | `-` *number* | none | 3 |
| [Has attribute](#has-attribute) | *attrset* `?` *attrpath* | none | 4 |
| List concatenation | *list* `++` *list* | right | 5 |
| [Multiplication](#arithmetic) | *number* `*` *number* | left | 6 |
| [Division](#arithmetic) | *number* `/` *number* | left | 6 |
| [Subtraction](#arithmetic) | *number* `-` *number* | left | 7 |
| [Addition](#arithmetic) | *number* `+` *number* | left | 7 |
| [String concatenation](#string-concatenation) | *string* `+` *string* | left | 7 |
| [Path concatenation](#path-concatenation) | *path* `+` *path* | left | 7 |
| [Path and string concatenation](#path-and-string-concatenation) | *path* `+` *string* | left | 7 |
| [String and path concatenation](#string-and-path-concatenation) | *string* `+` *path* | left | 7 |
| Logical negation (`NOT`) | `!` *bool* | none | 8 |
| [Update](#update) | *attrset* `//` *attrset* | right | 9 |
| [Less than](#comparison) | *expr* `<` *expr* | none | 10 |
| [Less than or equal to](#comparison) | *expr* `<=` *expr* | none | 10 |
| [Greater than](#comparison) | *expr* `>` *expr* | none | 10 |
| [Greater than or equal to](#comparison) | *expr* `>=` *expr* | none | 10 |
| [Equality](#equality) | *expr* `==` *expr* | none | 11 |
| Inequality | *expr* `!=` *expr* | none | 11 |
| [Logical conjunction](#logical-conjunction) (`AND`) | *bool* `&&` *bool* | left | [12](#precedence-and-disjunctive-normal-form) |
| [Logical disjunction](#logical-disjunction) (`OR`) | *bool* `\|\|` *bool* | left | [13](#precedence-and-disjunctive-normal-form) |
| [Logical implication](#logical-implication) | *bool* `->` *bool* | right | 14 |
| [Pipe operator](#pipe-operators) (experimental) | *expr* `\|>` *func* | left | 15 |
| [Pipe operator](#pipe-operators) (experimental) | *func* `<\|` *expr* | right | 15 |

## Attribute selection

> **Syntax**
>
> *attrset* `.` *attrpath* \[ `or` *expr* \]

Select the attribute denoted by attribute path *attrpath* from [attribute set](types.md#attribute-set) *attrset*. If the attribute doesn’t exist, return the *expr* after `or` if provided, otherwise abort evaluation.

## Function application

> **Syntax**
>
> *func* *expr*

Apply the callable value *func* to the argument *expr*. Note the absence of any visible operator symbol. A callable value is either:

- a [user-defined function](syntax.md#functions)
- a [built-in](builtins.md) function
- an attribute set with a [`__functor` attribute](syntax.md#attribute-set)

> **Warning:** [List](types.md#list) items are also separated by whitespace, which means that function calls in list items must be enclosed by parentheses.

## Has attribute

> **Syntax**
>
> *attrset* `?` *attrpath*

Test whether [attribute set](types.md#attribute-set) *attrset* contains the attribute denoted by *attrpath*. The result is a [Boolean](types.md#boolean) value.

See also: [`builtins.hasAttr`](builtins/hasattr-s-set.md)

After evaluating *attrset* and *attrpath*, the computational complexity is O(log(*n*)) for *n* attributes in the *attrset*

## Arithmetic

Numbers will retain their type unless mixed with other numeric types: Pure integer operations will always return integers, whereas any operation involving at least one floating point number returns a floating point number.

Evaluation of the following numeric operations throws an evaluation error:

- Division by zero
- Integer overflow, that is, any operation yielding a result outside of the representable range of [Nix language integers](syntax.md#number)

See also [Comparison](#comparison) and [Equality](#equality).

The `+` operator is overloaded to also work on strings and paths.

## String concatenation

> **Syntax**
>
> *string* `+` *string*

Concatenate two [strings](types.md#string) and merge their [string contexts](string-context.md).

## Path concatenation

> **Syntax**
>
> *path* `+` *path*

Concatenate two [paths](types.md#path). The result is a path.

## Path and string concatenation

> **Syntax**
>
> *path* + *string*

Concatenate *[path](types.md#path)* with *[string](types.md#string)*. The result is a path.

> **Note:** The string must not have a [string context](string-context.md) that refers to a [store path](../store/store-path.md).

## String and path concatenation

> **Syntax**
>
> *string* + *path*

Concatenate *[string](types.md#string)* with *[path](types.md#path)*. The result is a string.

> **Important:** The file or directory at *path* must exist and is copied to the [store](../glossary.md#store). The path appears in the result as the corresponding [store path](../store/store-path.md).

## Update

> **Syntax**
>
> *attrset1* // *attrset2*

Update [attribute set](types.md#attribute-set) *attrset1* with names and values from *attrset2*.

The returned attribute set will have all of the attributes in *attrset1* and *attrset2*. If an attribute name is present in both, the attribute value from the latter is taken.

This operator is [strict](evaluation.md#strictness) in both *attrset1* and *attrset2*. That means that both arguments are evaluated to [weak head normal form](evaluation.md#values), so the attribute sets themselves are evaluated, but their attribute values are not evaluated.

## Comparison

Comparison is

- [arithmetic](#arithmetic) for [numbers](types.md#float)
- lexicographic for [strings](types.md#string) and [paths](types.md#path)
- item-wise lexicographic for [lists](types.md#list): elements at the same index in both lists are compared according to their type and skipped if they are equal.

All comparison operators are implemented in terms of `<`, and the following equivalencies hold:

| comparison   | implementation        |
|--------------|-----------------------|
| *a* `<=` *b* | `! (` *b* `<` *a* `)` |
| *a* `>` *b*  | *b* `<` *a*           |
| *a* `>=` *b* | `! (` *a* `<` *b* `)` |

## Equality

- [Attribute sets](types.md#attribute-set) are compared first by attribute names and then by items until a difference is found.
- [Lists](types.md#list) are compared first by length and then by items until a difference is found.
- Comparison of distinct [functions](syntax.md#functions) returns `false`, but identical functions may be subject to [value identity optimization](#value-identity-optimization).
- Numbers are type-compatible, see [arithmetic](#arithmetic) operators.
- Floating point numbers only differ up to a limited precision.

The `==` operator is [strict](evaluation.md#strictness) in both arguments; when comparing composite types ([attribute sets](types.md#attribute-set) and [lists](types.md#list)), it is partially strict in their contained values: they are evaluated until a difference is found.

### Value identity optimization

Nix performs equality comparisons of nested values by pointer equality or more abstractly, *identity*. Nix semantics ideally do not assign a unique identity to values as they are created, but equality is an exception to this rule. The disputable benefit of this is that it is more efficient, and it allows cyclical structures to be compared, e.g. `let x = { x = x; }; in x == x` evaluates to `true`. However, as a consequence, it makes a function equal to itself when the comparison is made in a list or attribute set, in contradiction to a simple direct comparison.

## Logical conjunction

> **Syntax**
>
> *bool1* `&&` *bool2*

Logical AND. Equivalent to `if` *bool1* `then` *bool2* `else false`.

This operator is [strict](evaluation.md#strictness) in *bool1*, but only evaluates *bool2* if *bool1* is `true`.

> **Example**
>
> ```nix
> true && false
> => false
>
> false && throw "never evaluated"
> => false
> ```

## Logical disjunction

> **Syntax**
>
> *bool1* `||` *bool2*

Logical OR. Equivalent to `if` *bool1* `then true` `else` *bool2*.

This operator is [strict](evaluation.md#strictness) in *bool1*, but only evaluates *bool2* if *bool1* is `false`.

> **Example**
>
> ```nix
> true || false
> => true
>
> true || throw "never evaluated"
> => true
> ```

### Precedence and disjunctive normal form

The precedence of `&&` and `||` aligns with disjunctive normal form. Without parentheses, an expression describes multiple "permissible situations" (connected by `||`), where each situation consists of multiple simultaneous conditions (connected by `&&`).

For example, `A || B && C || D && E` is parsed as `A || (B && C) || (D && E)`, describing three permissible situations: A holds, or both B and C hold, or both D and E hold.

## Logical implication

> **Syntax**
>
> *bool1* `->` *bool2*

Logical implication. Equivalent to `!`*bool1* `||` *bool2* (or `if` *bool1* `then` *bool2* `else true`).

This operator is [strict](evaluation.md#strictness) in *bool1*, but only evaluates *bool2* if *bool1* is `true`.

> **Example**
>
> ```nix
> true -> false
> => false
>
> false -> throw "never evaluated"
> => true
> ```

## Pipe operators

- *a* `|>` *b* is equivalent to *b* *a*
- *a* `<|` *b* is equivalent to *a* *b*

> **Example**
>
> ```
> nix-repl> 1 |> builtins.add 2 |> builtins.mul 3
> 9
>
> nix-repl> builtins.add 1 <| builtins.mul 2 <| 3
> 7
> ```

> **Warning:** This syntax is part of an [experimental feature](../development/experimental-features.md) and may change in future releases.
>
> To use this syntax, make sure the [`pipe-operators` experimental feature](../development/experimental-features.md#pipe-operators) is enabled. For example, include the following in [`nix.conf`](../command-ref/conf-file.md):
>
> ```
> extra-experimental-features = pipe-operators
> ```
