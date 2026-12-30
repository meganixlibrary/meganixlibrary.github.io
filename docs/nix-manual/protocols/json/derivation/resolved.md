---
title: "Resolved Derivation"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/derivation/resolved.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Derivation > Resolved Derivation"
---

# Resolved Derivation

**Title:** Resolved Derivation

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** Experimental JSON representation of a resolved Nix derivation (version 4).

This schema describes the JSON representation of Nix's `BasicDerivation` type, which is a derivation with all input derivation dependencies resolved to store paths. This is the result of `Derivation::tryResolve`.

This is called "version 4" because we wish to keep it in sync with the [primary (not necessarily resolved) JSON schema](index.md), but actually it is the first version for this format.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [name](#1-property-name) | string | No | Derivation name |
| \+ [version](#2-property-version) | const | No | Format version (must be 4) |
| \+ [outputs](#3-property-outputs) | object | No | Output specifications |
| \+ [system](#4-property-system) | string | No | Build system type |
| \+ [builder](#5-property-builder) | string | No | Build program path |
| \+ [args](#6-property-args) | array of string | No | Builder arguments |
| \+ [env](#7-property-env) | object | No | Environment variables |
| \- [structuredAttrs](#8-property-structuredattrs) | object | No | Structured attributes |
| \+ [inputs](#9-property-inputs) | array | No | Input source paths |

## 1. Property `name`

**Title:** Derivation name

|  |  |
|----|----|
| **Type** | `string` |
| **Required** | Yes |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** The name of the derivation. Used when calculating store paths for the derivation's outputs.

## 2. Property `version`

**Title:** Format version (must be 4)

|  |  |
|----|----|
| **Type** | `const` |
| **Required** | Yes |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** Must be `4`. This is a guard that allows us to continue evolving this format. The choice of `3` is fairly arbitrary, but corresponds to this informal version:

- Version 0: ATerm format

- Version 1: Original JSON format, with ugly `"r:sha256"` inherited from ATerm format.

- Version 2: Separate `method` and `hashAlgo` fields in output specs

- Version 3: Drop store dir from store paths, just include base name.

- Version 4: Two cleanups, batched together to lesson churn:

  - Reorganize inputs into nested structure (`inputs.srcs` and `inputs.drvs`)

  - Use canonical content address JSON format for floating content addressed derivation outputs.

Note that while this format is experimental, the maintenance of versions is best-effort, and not promised to identify every change.

Specific value: `4`

## 3. Property `outputs`

**Title:** Output specifications

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](#31-property-derivation-output) |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** Information about the output paths of the derivation. This is a JSON object with one member per output, where the key is the output name and the value is a JSON object as described.

> **Example**
>
> ```json
> "outputs": {
>   "out": {
>     "method": "nar",
>     "hashAlgo": "sha256",
>     "hash": "6fc80dcc62179dbc12fc0b5881275898f93444833d21b89dfe5f7fbcbb1d0d62"
>   }
> }
> ```

| Property              | Type   | Pattern | Title/Description |
|-----------------------|--------|---------|-------------------|
| \- [](#31-property-derivation-output) | object | No      | Derivation Output |

### 3.1. Property `Derivation Output`

**Title:** Derivation Output

|                           |                          |
|---------------------------|--------------------------|
| **Type**                  | `combining`              |
| **Required**              | No                       |
| **Additional properties** | Any type allowed         |
| **Defined in**            | #/\$defs/output/overall |

**Description:** A single output of a derivation, with different variants for different output types.

| One of(Option)                                      |
|-----------------------------------------------------|
| [Input-Addressed Output](#311-property-input-addressed-output)            |
| [Fixed Content-Addressed Output](#312-property-fixed-content-addressed-output)    |
| [Floating Content-Addressed Output](#313-property-floating-content-addressed-output) |
| [Deferred Output](#314-property-deferred-output)                   |
| [Impure Output](#315-property-impure-output)                     |

#### 3.1.1. Property `Input-Addressed Output`

**Title:** Input-Addressed Output

|                           |                                 |
|---------------------------|---------------------------------|
| **Type**                  | `object`                        |
| **Required**              | No                              |
| **Additional properties** | Not allowed                     |
| **Defined in**            | #/\$defs/output/inputAddressed |

**Description:** The traditional non-fixed-output derivation type. The output path is determined from the derivation itself.

See [Input-addressing derivation outputs](../../../store/derivation/outputs/input-address.md) for more details.

| Property                  | Type   | Pattern | Title/Description |
|---------------------------|--------|---------|-------------------|
| \+ [path](#3111-property-path) | string | No      | Output path       |

##### 3.1.1.1. Property `path`

**Title:** Output path

|                |                    |
|----------------|--------------------|
| **Type**       | `string`           |
| **Required**   | Yes                |
| **Defined in** | store-path-v1.yaml |

**Description:** The output path determined from the derivation itself.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

#### 3.1.2. Property `Fixed Content-Addressed Output`

**Title:** Fixed Content-Addressed Output

|                           |                          |
|---------------------------|--------------------------|
| **Type**                  | `object`                 |
| **Required**              | No                       |
| **Additional properties** | Not allowed              |
| **Defined in**            | #/\$defs/output/caFixed |

**Description:** The output is content-addressed, and the content-address is fixed in advance.

See [Fixed-output content-addressing](../../../store/derivation/outputs/content-address.md#fixed-output-content-addressing) for more details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [method](#3121-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hash](#3122-property-hash) | string | No | Expected hash value |

##### 3.1.2.1. Property `method`

**Title:** Content-Addressing Method

|                |                                                    |
|----------------|----------------------------------------------------|
| **Type**       | `enum (of string)`                                 |
| **Required**   | Yes                                                |
| **Defined in** | [JSON format for `ContentAddress`](../content-address.md#1-property-method) |

**Description:** Method of content addressing used for this output.

Must be one of:

- "flat"
- "nar"
- "text"
- "git"

##### 3.1.2.2. Property `hash`

**Title:** Expected hash value

|                |                                          |
|----------------|------------------------------------------|
| **Type**       | `string`                                 |
| **Required**   | Yes                                      |
| **Defined in** | [JSON format for `Hash`](../hash.md) |

**Description:** The expected content hash.

**Examples:**

```json
"sha256-ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0="
```

```json
"sha512-IEqPxt2oLwoM7XvrjgikFlfBbvRosiioJ5vjMacDwzWW/RXBOxsH+aodO+pXeJygMa2Fx6cd1wNU7GMSOMo0RQ=="
```

| Restrictions |  |
|----|----|
| **Must match regular expression** | `^(blake3\|md5\|sha1\|sha256\|sha512)-[A-Za-z0-9+/]+=*$` [Test](https://regex101.com/?regex=%5E%28blake3%7Cmd5%7Csha1%7Csha256%7Csha512%29-%5BA-Za-z0-9%2B%2F%5D%2B%3D%2A%24&testString=%22sha256-ungWv48Bz%2BpBQUDeXa4iI7ADYaOWF3qctBD%2FYfIAFa0%3D%22) |

#### 3.1.3. Property `Floating Content-Addressed Output`

**Title:** Floating Content-Addressed Output

|                           |                             |
|---------------------------|-----------------------------|
| **Type**                  | `object`                    |
| **Required**              | No                          |
| **Additional properties** | Not allowed                 |
| **Defined in**            | #/\$defs/output/caFloating |

**Description:** Floating-output derivations, whose outputs are content addressed, but not fixed, and so the output paths are dynamically calculated from whatever the output ends up being.

See [Floating Content-Addressing](../../../store/derivation/outputs/content-address.md#floating-content-addressing) for more details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [method](#3131-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hashAlgo](#3132-property-hashalgo) | enum (of string) | No | Hash algorithm |

##### 3.1.3.1. Property `method`

**Title:** Content-Addressing Method

|                        |                          |
|------------------------|--------------------------|
| **Type**               | `enum (of string)`       |
| **Required**           | Yes                      |
| **Same definition as** | [method](#3121-property-method) |

**Description:** Method of content addressing used for this output.

##### 3.1.3.2. Property `hashAlgo`

**Title:** Hash algorithm

|                |                                          |
|----------------|------------------------------------------|
| **Type**       | `enum (of string)`                       |
| **Required**   | Yes                                      |
| **Defined in** | [JSON format for `Hash`](../hash.md) |

**Description:** What hash algorithm to use for the given method of content-addressing.

Must be one of:

- "blake3"
- "md5"
- "sha1"
- "sha256"
- "sha512"

#### 3.1.4. Property `Deferred Output`

**Title:** Deferred Output

|                           |                           |
|---------------------------|---------------------------|
| **Type**                  | `object`                  |
| **Required**              | No                        |
| **Additional properties** | Any type allowed          |
| **Defined in**            | #/\$defs/output/deferred |

**Description:** Input-addressed output which depends on a (CA) derivation whose outputs (and thus their content-address are not yet known.

#### 3.1.5. Property `Impure Output`

**Title:** Impure Output

|                           |                         |
|---------------------------|-------------------------|
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Not allowed             |
| **Defined in**            | #/\$defs/output/impure |

**Description:** Impure output which is just like a floating content-addressed output, but this derivation runs without sandboxing. As such, we don't record it in the build trace, under the assumption that if we need it again, we should rebuild it, as it might produce something different.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [impure](#3151-property-impure) | const | No | \- |
| \+ [method](#3152-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hashAlgo](#3153-property-hashalgo) | enum (of string) | No | Hash algorithm |

##### 3.1.5.1. Property `impure`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | Yes     |

Specific value: `true`

##### 3.1.5.2. Property `method`

**Title:** Content-Addressing Method

|                        |                          |
|------------------------|--------------------------|
| **Type**               | `enum (of string)`       |
| **Required**           | Yes                      |
| **Same definition as** | [method](#3121-property-method) |

**Description:** How the file system objects will be serialized for hashing.

##### 3.1.5.3. Property `hashAlgo`

**Title:** Hash algorithm

|                |                                          |
|----------------|------------------------------------------|
| **Type**       | `enum (of string)`                       |
| **Required**   | Yes                                      |
| **Defined in** | [JSON format for `Hash`](../hash.md) |

**Description:** How the serialization will be hashed.

Must be one of:

- "blake3"
- "md5"
- "sha1"
- "sha256"
- "sha512"

## 4. Property `system`

**Title:** Build system type

|  |  |
|----|----|
| **Type** | `string` |
| **Required** | Yes |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** The system type on which this derivation is to be built (e.g. `x86_64-linux`).

## 5. Property `builder`

**Title:** Build program path

|  |  |
|----|----|
| **Type** | `string` |
| **Required** | Yes |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** Absolute path of the program used to perform the build. Typically this is the `bash` shell (e.g. `/nix/store/p4xlj4imjbnm4v0x5jf4qysvyjjlgq1d-bash-4.4-p23/bin/bash`).

## 6. Property `args`

**Title:** Builder arguments

|  |  |
|----|----|
| **Type** | `array of string` |
| **Required** | Yes |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** Command-line arguments passed to the `builder`.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|---------------------------------|-------------|
| [args items](#61-args-items)    | \-          |

### 6.1. args items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 7. Property `env`

**Title:** Environment variables

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](#71-property-additionalproperties) |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** Environment variables passed to the `builder`.

| Property              | Type   | Pattern | Title/Description |
|-----------------------|--------|---------|-------------------|
| \- [](#71-property-additionalproperties) | string | No      | \-                |

### 7.1. Property `additionalProperties`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 8. Property `structuredAttrs`

**Title:** Structured attributes

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | No |
| **Additional properties** | Any type allowed |
| **Defined in** | derivation-v4.yaml[JSON format for `Derivation`](index.md) |

**Description:** [Structured Attributes](../../../store/derivation/index.md#structured-attributes), only defined if the derivation contains them. Structured attributes are JSON, and thus embedded as-is.

| Property              | Type   | Pattern | Title/Description |
|-----------------------|--------|---------|-------------------|
| \- [](resolved.md) | object | No      | \-                |

## 9. Property `inputs`

**Title:** Input source paths

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** List of store paths on which this resolved derivation depends. Since all derivation inputs have been resolved, only source paths remain.

> **Example**
>
> ```json
> "inputs": [
>   "b8nwz167km1yciqpwzjj24f8jcy8pq1h-separate-debug-info.sh",
>   "f1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-dep1-out"
> ]
> ```

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Store Path](#91-store-path) | A [store path](../../../store/store-path.md) identifying a store object. ... |

### 9.1. Store Path

**Title:** Store Path

|                        |                        |
|------------------------|------------------------|
| **Type**               | `string`               |
| **Required**           | No                     |
| **Same definition as** | [path](#3111-property-path) |

**Description:** A [store path](../../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.

## Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)

## Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

------------------------------------------------------------------------
