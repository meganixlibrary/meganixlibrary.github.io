---
title: "Store: Structure"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#structure-2"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

#### 3.1.9.2. Property `drvs`

**Title:** Input derivations

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | Yes         |
| **Additional properties** | Not allowed |

**Description:** Mapping of derivation paths to lists of output names they provide.

> **Example**
>
> ```json
> "drvs": {
>   "6lkh5yi7nlb7l6dr8fljlli5zfd9hq58-curl-7.73.0.drv": ["dev"],
>   "fn3kgnfzl5dzym26j8g907gq3kbm8bfh-unzip-6.0.drv": ["out"]
> }
> ```
>
> specifies that this derivation depends on the `dev` output of `curl`, and the `out` output of `unzip`.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [^\[0123456789abcdfghijklmnpqrsvwxyz\]{32}-.+.drv\$](structure-3.md#31921-pattern-property-store-path) | Combination | Yes | Store Path |

##### 3.1.9.2.1. Pattern Property `Store Path`

> All properties whose name matches the regular expression `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+\.drv$` ([Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%5C.drv%24)) must respect the following conditions

**Title:** Store Path

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** A store path to a derivation, mapped to the outputs of that derivation.

| One of(Option)                     |
|------------------------------------|
| [Output Names](structure-3.md#319211-property-output-names)    |
| [Dynamic Outputs](structure-3.md#319212-property-dynamic-outputs) |

##### 3.1.9.2.1.1. Property `Output Names`

**Title:** Output Names

|                |                       |
|----------------|-----------------------|
| **Type**       | `array`               |
| **Required**   | No                    |
| **Defined in** | #/\$defs/outputNames |

**Description:** Set of names of derivation outputs to depend on

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Output name](structure-3.md#3192111-output-name) | Name of the derivation output to depend on |

##### 3.1.9.2.1.1.1. Output name

**Title:** Output name

|                |                      |
|----------------|----------------------|
| **Type**       | `string`             |
| **Required**   | No                   |
| **Defined in** | #/\$defs/outputName |

**Description:** Name of the derivation output to depend on

##### 3.1.9.2.1.2. Property `Dynamic Outputs`

**Title:** Dynamic Outputs

|                           |                          |
|---------------------------|--------------------------|
| **Type**                  | `object`                 |
| **Required**              | No                       |
| **Additional properties** | Any type allowed         |
| **Defined in**            | #/\$defs/dynamicOutputs |

**Description:** **Experimental feature**: [`dynamic-derivations`](../../../development/experimental-features.md#dynamic-derivations)

This recursive data type allows for depending on outputs of outputs.

| Property                             | Type   | Pattern | Title/Description |
|--------------------------------------|--------|---------|-------------------|
| \- [outputs](structure-3.md#3192121-property-outputs)        | array  | No      | Output Names      |
| \- [dynamicOutputs](structure-3.md#3192122-property-dynamicoutputs) | object | No      | Dynamic Outputs   |

##### 3.1.9.2.1.2.1. Property `outputs`

**Title:** Output Names

|                        |                                 |
|------------------------|---------------------------------|
| **Type**               | `array`                         |
| **Required**           | No                              |
| **Same definition as** | [Output Names](structure-3.md#319211-property-output-names) |

**Description:** Set of names of derivation outputs to depend on

##### 3.1.9.2.1.2.2. Property `dynamicOutputs`

**Title:** Dynamic Outputs

|                           |                                    |
|---------------------------|------------------------------------|
| **Type**                  | `object`                           |
| **Required**              | No                                 |
| **Additional properties** | Any type allowed                   |
| **Same definition as**    | [Dynamic Outputs](structure-3.md#319212-property-dynamic-outputs) |

**Description:** **Experimental feature**: [`dynamic-derivations`](../../../development/experimental-features.md#dynamic-derivations)

This recursive data type allows for depending on outputs of outputs.
