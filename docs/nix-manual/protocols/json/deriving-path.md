---
title: "Deriving Path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/deriving-path.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Deriving Path"
---

# Deriving Path

**Title:** Deriving Path

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** This schema describes the JSON representation of Nix's [Deriving Path](../../store/derivation/index.md#deriving-path).

| One of(Option)            |
|---------------------------|
| [Constant](#1-property-constant) |
| [Output](#2-property-output)   |

## 1. Property `Constant`

**Title:** Constant

|                |                    |
|----------------|--------------------|
| **Type**       | `string`           |
| **Required**   | No                 |
| **Defined in** | store-path-v1.yaml |

**Description:** See [Constant](../../store/derivation/index.md#deriving-path) deriving path.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

## 2. Property `Output`

**Title:** Output

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** See [Output](../../store/derivation/index.md#deriving-path) deriving path.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [drvPath](#21-property-drvpath) | object | No | Deriving Path |
| \+ [output](#22-property-output) | string | No | The name of an output produced by that derivation (e.g. "out", "doc", etc.). |

### 2.1. Property `drvPath`

**Title:** Deriving Path

|                           |                                |
|---------------------------|--------------------------------|
| **Type**                  | `combining`                    |
| **Required**              | Yes                            |
| **Additional properties** | Any type allowed               |
| **Same definition as**    | [Deriving Path](deriving-path.md) |

**Description:** A deriving path to a [Derivation](../../store/derivation/index.md#store-derivation), whose output is being referred to.

### 2.2. Property `output`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of an output produced by that derivation (e.g. "out", "doc", etc.).

------------------------------------------------------------------------

## Examples

### Constant

```json
"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"
```

### Output of static derivation

```json
{
  "drvPath": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv",
  "output": "bar"
}
```

### Output of dynamic derivation

```json
{
  "drvPath": {
    "drvPath": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv",
    "output": "bar"
  },
  "output": "baz"
}
```
