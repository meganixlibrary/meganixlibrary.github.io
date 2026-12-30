---
title: "Store: 4. Property buildTrace"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#4-property-buildtrace"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: 4. Property buildTrace

**Title:** Build Trace

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | Yes         |
| **Additional properties** | Not allowed |

**Description:** Map of output hashes (base64 SHA256) to maps of output names to realisations. Records which outputs have been built and their realisations. See [Build Trace](../../../store/build-trace.md) for more details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [^\[A-Za-z0-9+/\]{43}=\$](4-property-buildtrace.md#41-pattern-property-a-za-z0-943) | object | Yes | \- |

## 4.1. Pattern Property `^[A-Za-z0-9+/]{43}=$`

> All properties whose name matches the regular expression `^[A-Za-z0-9+/]{43}=$` ([Test](https://regex101.com/?regex=%5E%5BA-Za-z0-9%2B/%5D%7B43%7D%3D%24)) must respect the following conditions

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | No |
| **Additional properties** | [Each additional property must conform to the schema](4-property-buildtrace.md#411-property-build-trace-value) |

| Property               | Type   | Pattern | Title/Description |
|------------------------|--------|---------|-------------------|
| \- [](4-property-buildtrace.md#411-property-build-trace-value) | object | No      | Build Trace Value |

### 4.1.1. Property `Build Trace Value`

**Title:** Build Trace Value

|                           |                                           |
|---------------------------|-------------------------------------------|
| **Type**                  | `object`                                  |
| **Required**              | No                                        |
| **Additional properties** | Any type allowed                          |
| **Defined in**            | ./build-trace-entry-v3.yaml#/\$defs/value |

**Description:** A [build trace entry](../../../store/build-trace.md#build-trace) is a key-value pair. This is the "value" part, describing an output.

| Property                         | Type   | Pattern | Title/Description |
|----------------------------------|--------|---------|-------------------|
| \+ [outPath](4-property-buildtrace.md#4111-property-outpath)    | string | No      | Output Store Path |
| \+ [signatures](4-property-buildtrace.md#4112-property-signatures) | array  | No      | Build Signatures  |

#### 4.1.1.1. Property `outPath`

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

#### 4.1.1.2. Property `signatures`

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
| [Signature](4-property-buildtrace.md#41121-signature) | A cryptographic signature along with the name of the key that produced it. ... |

##### 4.1.1.2.1. Signature

**Title:** Signature

|                           |                              |
|---------------------------|------------------------------|
| **Type**                  | `object`                     |
| **Required**              | No                           |
| **Additional properties** | Any type allowed             |
| **Same definition as**    | [Signature](structure-2.md#211111-signature) |

**Description:** A cryptographic signature along with the name of the key that produced it.

This schema describes the JSON representation of signatures as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.
