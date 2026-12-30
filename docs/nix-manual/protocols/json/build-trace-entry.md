---
title: "Build Trace Entry"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/build-trace-entry.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Build Trace Entry"
---

# Build Trace Entry

**Title:** Build Trace Entry

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** A record of a successful build outcome for a specific derivation output.

This schema describes the JSON representation of an [entry](../../store/build-trace.md#build-trace) in a [build trace](../../store/build-trace.md).

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#ca-derivations) and subject to change.

## Version History

- Version 1: Original format

- Version 2:

  - Remove `dependentRealisations`

- Version 3:

  - Use `drvPath` not `drvHash` to refer to derivation in a more conventional way.
  - Separate into `key` and `value`
  - Use 2nd version of signatures format (objects, not strings)

| Property                  | Type   | Pattern | Title/Description |
|---------------------------|--------|---------|-------------------|
| \+ [key](#1-property-key)   | object | No      | Build Trace Key   |
| \+ [value](#2-property-value) | object | No      | Build Trace Value |

## 1. Property `key`

**Title:** Build Trace Key

|                           |               |
|---------------------------|---------------|
| **Type**                  | `object`      |
| **Required**              | Yes           |
| **Additional properties** | Not allowed   |
| **Defined in**            | #/\$defs/key |

**Description:** A [build trace entry](../../store/build-trace.md#build-trace) is a key-value pair. This is the "key" part, referring to a derivation and output.

| Property                       | Type   | Pattern | Title/Description |
|--------------------------------|--------|---------|-------------------|
| \+ [drvPath](#11-property-drvpath)    | string | No      | Derivation Path   |
| \+ [outputName](#12-property-outputname) | string | No      | Output Name       |

### 1.1. Property `drvPath`

**Title:** Derivation Path

|                |                    |
|----------------|--------------------|
| **Type**       | `string`           |
| **Required**   | Yes                |
| **Defined in** | store-path-v1.yaml |

**Description:** The store path of the derivation that was built.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

### 1.2. Property `outputName`

**Title:** Output Name

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** Name of the specific output (e.g., "out", "dev", "doc")

## 2. Property `value`

**Title:** Build Trace Value

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `object`         |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |
| **Defined in**            | #/\$defs/value  |

**Description:** A [build trace entry](../../store/build-trace.md#build-trace) is a key-value pair. This is the "value" part, describing an output.

| Property                        | Type   | Pattern | Title/Description |
|---------------------------------|--------|---------|-------------------|
| \+ [outPath](#21-property-outpath)     | string | No      | Output Store Path |
| \+ [signatures](#22-property-signatures) | array  | No      | Build Signatures  |

### 2.1. Property `outPath`

**Title:** Output Store Path

|                |                    |
|----------------|--------------------|
| **Type**       | `string`           |
| **Required**   | Yes                |
| **Defined in** | store-path-v1.yaml |

**Description:** The path to the store object that resulted from building this derivation for the given output name.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

### 2.2. Property `signatures`

**Title:** Build Signatures

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** A set of cryptographic signatures attesting to the authenticity of this build trace entry.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Signature](#221-signature) | A cryptographic signature along with the name of the key that produced it. ... |

#### 2.2.1. Signature

**Title:** Signature

|                           |                   |
|---------------------------|-------------------|
| **Type**                  | `object`          |
| **Required**              | No                |
| **Additional properties** | Any type allowed  |
| **Defined in**            | signature-v2.yaml |

**Description:** A cryptographic signature along with the name of the key that produced it.

This schema describes the JSON representation of signatures as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Version History

- Version 1: Colon-separated string in the format `<key-name>:<signature-in-Base64>`

- Version 2: Structured object with `keyName` and `sig` fields

| Property                     | Type   | Pattern | Title/Description |
|------------------------------|--------|---------|-------------------|
| \+ [keyName](#2211-property-keyname) | string | No      | Key Name          |
| \+ [sig](#2212-property-sig)     | string | No      | Signature Data    |

##### 2.2.1.1. Property `keyName`

**Title:** Key Name

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of the key used to produce this signature

##### 2.2.1.2. Property `sig`

**Title:** Signature Data

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The raw signature bytes, Base64-encoded

------------------------------------------------------------------------

## Examples

### Simple build trace entry

```json
{
  "key": {
    "drvPath": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar.drv",
    "outputName": "foo"
  },
  "value": {
    "outPath": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo",
    "signatures": []
  }
}
```

### Build trace entry with signature

```json
{
  "key": {
    "drvPath": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar.drv",
    "outputName": "foo"
  },
  "value": {
    "outPath": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv",
    "signatures": [
      {
        "keyName": "asdf",
        "sig": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=="
      }
    ]
  }
}
```
