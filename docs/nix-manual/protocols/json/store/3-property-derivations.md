---
title: "Store: 3. Property derivations"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#3-property-derivations"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: 3. Property derivations

**Title:** Derivations

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | Yes         |
| **Additional properties** | Not allowed |

**Description:** Map of [store path](../../../store/store-path.md) base names (always ending in `.drv`) to [derivations](../../../store/derivation/index.md).

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [^\[0123456789abcdfghijklmnpqrsvwxyz\]{32}-.+.drv\$](3-property-derivations.md#31-pattern-property-derivation) | object | Yes | Derivation |

## 3.1. Pattern Property `Derivation`

> All properties whose name matches the regular expression `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+\.drv$` ([Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%5C.drv%24)) must respect the following conditions

**Title:** Derivation

|                           |                                                |
|---------------------------|------------------------------------------------|
| **Type**                  | `object`                                       |
| **Required**              | No                                             |
| **Additional properties** | Not allowed                                    |
| **Defined in**            | [JSON format for `Derivation`](../derivation/index.md) |

**Description:** Experimental JSON representation of a Nix derivation (version 4).

This schema describes the JSON representation of Nix's `Derivation` type.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [name](3-property-derivations.md#311-property-name) | string | No | Derivation name |
| \+ [version](3-property-derivations.md#312-property-version) | const | No | Format version (must be 4) |
| \+ [outputs](3-property-derivations.md#313-property-outputs) | object | No | Output specifications |
| \+ [system](3-property-derivations.md#314-property-system) | string | No | Build system type |
| \+ [builder](3-property-derivations.md#315-property-builder) | string | No | Build program path |
| \+ [args](3-property-derivations.md#316-property-args) | array of string | No | Builder arguments |
| \+ [env](3-property-derivations.md#317-property-env) | object | No | Environment variables |
| \- [structuredAttrs](3-property-derivations.md#318-property-structuredattrs) | object | No | Structured attributes |
| \+ [inputs](3-property-derivations.md#319-property-inputs) | object | No | Derivation inputs |

### 3.1.1. Property `name`

**Title:** Derivation name

|                |                                                 |
|----------------|-------------------------------------------------|
| **Type**       | `string`                                        |
| **Required**   | Yes                                             |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

**Description:** The name of the derivation. Used when calculating store paths for the derivation's outputs.

### 3.1.2. Property `version`

**Title:** Format version (must be 4)

|                |                                                 |
|----------------|-------------------------------------------------|
| **Type**       | `const`                                         |
| **Required**   | Yes                                             |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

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

### 3.1.3. Property `outputs`

**Title:** Output specifications

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](3-property-derivations.md#3131-property-derivation-output) |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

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

| Property               | Type   | Pattern | Title/Description |
|------------------------|--------|---------|-------------------|
| \- [](3-property-derivations.md#3131-property-derivation-output) | object | No      | Derivation Output |

#### 3.1.3.1. Property `Derivation Output`

**Title:** Derivation Output

|                           |                          |
|---------------------------|--------------------------|
| **Type**                  | `combining`              |
| **Required**              | No                       |
| **Additional properties** | Any type allowed         |
| **Defined in**            | #/\$defs/output/overall |

**Description:** A single output of a derivation, with different variants for different output types.

| One of(Option)                                       |
|------------------------------------------------------|
| [Input-Addressed Output](3-property-derivations.md#31311-property-input-addressed-output)            |
| [Fixed Content-Addressed Output](3-property-derivations.md#31312-property-fixed-content-addressed-output)    |
| [Floating Content-Addressed Output](3-property-derivations.md#31313-property-floating-content-addressed-output) |
| [Deferred Output](3-property-derivations.md#31314-property-deferred-output)                   |
| [Impure Output](3-property-derivations.md#31315-property-impure-output)                     |

##### 3.1.3.1.1. Property `Input-Addressed Output`

**Title:** Input-Addressed Output

|                           |                                 |
|---------------------------|---------------------------------|
| **Type**                  | `object`                        |
| **Required**              | No                              |
| **Additional properties** | Not allowed                     |
| **Defined in**            | #/\$defs/output/inputAddressed |

**Description:** The traditional non-fixed-output derivation type. The output path is determined from the derivation itself.

See [Input-addressing derivation outputs](../../../store/derivation/outputs/input-address.md) for more details.

| Property                   | Type   | Pattern | Title/Description |
|----------------------------|--------|---------|-------------------|
| \+ [path](3-property-derivations.md#313111-property-path) | string | No      | Output path       |

##### 3.1.3.1.1.1. Property `path`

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

##### 3.1.3.1.2. Property `Fixed Content-Addressed Output`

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
| \+ [method](structure.md#211621-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hash](structure.md#211622-property-hash) | string | No | Expected hash value |

##### 3.1.3.1.2.1. Property `method`

**Title:** Content-Addressing Method

|                |                                                     |
|----------------|-----------------------------------------------------|
| **Type**       | `enum (of string)`                                  |
| **Required**   | Yes                                                 |
| **Defined in** | [JSON format for `ContentAddress`](../content-address.md#1-property-method) |

**Description:** Method of content addressing used for this output.

Must be one of:

- "flat"
- "nar"
- "text"
- "git"

##### 3.1.3.1.2.2. Property `hash`

**Title:** Expected hash value

|                |                                           |
|----------------|-------------------------------------------|
| **Type**       | `string`                                  |
| **Required**   | Yes                                       |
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

##### 3.1.3.1.3. Property `Floating Content-Addressed Output`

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
| \+ [method](3-property-derivations.md#313131-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hashAlgo](3-property-derivations.md#313132-property-hashalgo) | enum (of string) | No | Hash algorithm |

##### 3.1.3.1.3.1. Property `method`

**Title:** Content-Addressing Method

|                        |                           |
|------------------------|---------------------------|
| **Type**               | `enum (of string)`        |
| **Required**           | Yes                       |
| **Same definition as** | [method](structure.md#211621-property-method) |

**Description:** Method of content addressing used for this output.

##### 3.1.3.1.3.2. Property `hashAlgo`

**Title:** Hash algorithm

|                |                                           |
|----------------|-------------------------------------------|
| **Type**       | `enum (of string)`                        |
| **Required**   | Yes                                       |
| **Defined in** | [JSON format for `Hash`](../hash.md) |

**Description:** What hash algorithm to use for the given method of content-addressing.

Must be one of:

- "blake3"
- "md5"
- "sha1"
- "sha256"
- "sha512"

##### 3.1.3.1.4. Property `Deferred Output`

**Title:** Deferred Output

|                           |                           |
|---------------------------|---------------------------|
| **Type**                  | `object`                  |
| **Required**              | No                        |
| **Additional properties** | Any type allowed          |
| **Defined in**            | #/\$defs/output/deferred |

**Description:** Input-addressed output which depends on a (CA) derivation whose outputs (and thus their content-address are not yet known.

##### 3.1.3.1.5. Property `Impure Output`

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
| \+ [impure](3-property-derivations.md#313151-property-impure) | const | No | \- |
| \+ [method](3-property-derivations.md#313152-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hashAlgo](3-property-derivations.md#313153-property-hashalgo) | enum (of string) | No | Hash algorithm |

##### 3.1.3.1.5.1. Property `impure`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | Yes     |

Specific value: `true`

##### 3.1.3.1.5.2. Property `method`

**Title:** Content-Addressing Method

|                        |                           |
|------------------------|---------------------------|
| **Type**               | `enum (of string)`        |
| **Required**           | Yes                       |
| **Same definition as** | [method](structure.md#211621-property-method) |

**Description:** How the file system objects will be serialized for hashing.

##### 3.1.3.1.5.3. Property `hashAlgo`

**Title:** Hash algorithm

|                |                                           |
|----------------|-------------------------------------------|
| **Type**       | `enum (of string)`                        |
| **Required**   | Yes                                       |
| **Defined in** | [JSON format for `Hash`](../hash.md) |

**Description:** How the serialization will be hashed.

Must be one of:

- "blake3"
- "md5"
- "sha1"
- "sha256"
- "sha512"

### 3.1.4. Property `system`

**Title:** Build system type

|                |                                                 |
|----------------|-------------------------------------------------|
| **Type**       | `string`                                        |
| **Required**   | Yes                                             |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

**Description:** The system type on which this derivation is to be built (e.g. `x86_64-linux`).

### 3.1.5. Property `builder`

**Title:** Build program path

|                |                                                 |
|----------------|-------------------------------------------------|
| **Type**       | `string`                                        |
| **Required**   | Yes                                             |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

**Description:** Absolute path of the program used to perform the build. Typically this is the `bash` shell (e.g. `/nix/store/p4xlj4imjbnm4v0x5jf4qysvyjjlgq1d-bash-4.4-p23/bin/bash`).

### 3.1.6. Property `args`

**Title:** Builder arguments

|                |                                                 |
|----------------|-------------------------------------------------|
| **Type**       | `array of string`                               |
| **Required**   | Yes                                             |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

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
| [args items](3-property-derivations.md#3161-args-items)   | \-          |

#### 3.1.6.1. args items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

### 3.1.7. Property `env`

**Title:** Environment variables

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](3-property-derivations.md#3171-property-additionalproperties) |
| **Defined in** | [JSON format for `Derivation`](../derivation/index.md) |

**Description:** Environment variables passed to the `builder`.

| Property               | Type   | Pattern | Title/Description |
|------------------------|--------|---------|-------------------|
| \- [](3-property-derivations.md#3171-property-additionalproperties) | string | No      | \-                |

#### 3.1.7.1. Property `additionalProperties`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

### 3.1.8. Property `structuredAttrs`

**Title:** Structured attributes

|                           |                                                 |
|---------------------------|-------------------------------------------------|
| **Type**                  | `object`                                        |
| **Required**              | No                                              |
| **Additional properties** | Any type allowed                                |
| **Defined in**            | [JSON format for `Derivation`](../derivation/index.md) |

**Description:** [Structured Attributes](../../../store/derivation/index.md#structured-attributes), only defined if the derivation contains them. Structured attributes are JSON, and thus embedded as-is.

| Property               | Type   | Pattern | Title/Description |
|------------------------|--------|---------|-------------------|
| \- [](../store.md) | object | No      | \-                |

### 3.1.9. Property `inputs`

**Title:** Derivation inputs

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | Yes         |
| **Additional properties** | Not allowed |

**Description:** Input dependencies for the derivation, organized into source paths and derivation dependencies.

| Property                   | Type   | Pattern | Title/Description  |
|----------------------------|--------|---------|--------------------|
| \+ [srcs](3-property-derivations.md#3191-property-srcs) | array  | No      | Input source paths |
| \+ [drvs](structure-3.md#3192-property-drvs) | object | No      | Input derivations  |

#### 3.1.9.1. Property `srcs`

**Title:** Input source paths

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** List of store paths on which this derivation depends.

> **Example**
>
> ```json
> "srcs": [
>   "b8nwz167km1yciqpwzjj24f8jcy8pq1h-separate-debug-info.sh",
>   "ihzmilr413r8fb3ah30yjnhlb18c1laz-fix-pop-var-context-error.patch"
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
| [Store Path](3-property-derivations.md#31911-store-path) | A [store path](../../../store/store-path.md) identifying a store object. ... |

##### 3.1.9.1.1. Store Path

**Title:** Store Path

|                        |                         |
|------------------------|-------------------------|
| **Type**               | `string`                |
| **Required**           | No                      |
| **Same definition as** | [path](2-property-contents.md#2112-property-path) |

**Description:** A [store path](../../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.
