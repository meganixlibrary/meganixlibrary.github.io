---
title: ".narinfo Format"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/binary-cache/narinfo.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > Binary Cache > .narinfo Format"
---

# `.narinfo` Format

A `.narinfo` file contains the [metadata of a store object](../../store/store-object.md#store-object-metadata) in the [binary cache](index.md) format. It is a simple line-oriented format where each line is a `Key: Value` pair. Some keys (e.g. `Sig`) may appear multiple times.

The file is named `<hash>.narinfo`, where `<hash>` is the [hash part](../../store/store-path.md#store-path-base-name) of the store object's [store path](../../store/store-path.md).

The fields correspond to those documented in the [store object info](../json/store-object-info.md) JSON format:

| `.narinfo` field | JSON field | Differences |
|----|----|----|
| `StorePath` | [`path`](../json/store-object-info.md#32-property-path) | Full [store path](../../store/store-path.md) rather than [store path base name](../../store/store-path.md#store-path-base-name) |
| `URL` | [`url`](../json/store-object-info.md#313-property-url) |  |
| `Compression` | [`compression`](../json/store-object-info.md#314-property-compression) | Defaults to `bzip2` if omitted |
| `FileHash` | [`downloadHash`](../json/store-object-info.md#315-property-downloadhash) | String-encoded hash rather than structured |
| `FileSize` | [`downloadSize`](../json/store-object-info.md#316-property-downloadsize) |  |
| `NarHash` | [`narHash`](../json/store-object-info.md#33-property-narhash) | String-encoded hash rather than structured |
| `NarSize` | [`narSize`](../json/store-object-info.md#34-property-narsize) |  |
| `References` | [`references`](../json/store-object-info.md#35-property-references) | Space-separated [store path base names](../../store/store-path.md#store-path-base-name) rather than a JSON array |
| `Deriver` | [`deriver`](../json/store-object-info.md#38-property-deriver) | [Store path base name](../../store/store-path.md#store-path-base-name); `unknown-deriver` instead of `null` |
| `Sig` | [`signatures`](../json/store-object-info.md#311-property-signatures) | May appear multiple times rather than using an array |
| `CA` | [`ca`](../json/store-object-info.md#36-property-ca) | String-encoded [content address](../../store/store-object/content-address.md) rather than structured |

## Example

```
StorePath: /nix/store/n5wkd9frr45pa74if5gpz9j7mifg27fh-foo
URL: nar/1w1fff338fvdw53sqgamddn1b2xgds473pv6y13gizdbqjv4i5p3.nar.xz?sha256=1w1fff338fvdw53sqgamddn1b2xgds473pv6y13gizdbqjv4i5p3
Compression: xz
FileHash: sha256:09ymwqf5i9q7d4dm7x4pjjcqqj0qrcp5lnznbh42gfsci5hcbqqm
FileSize: 4029176
NarHash: sha256:09ymwqf5i9q7d4dm7x4pjjcqqj0qrcp5lnznbh42gfsci5hcbqqm
NarSize: 34878
References: g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar n5wkd9frr45pa74if5gpz9j7mifg27fh-foo
Deriver: g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar.drv
Sig: asdf:AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==
Sig: qwer:AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==
CA: fixed:r:sha256:1lr187v6dck1rjh2j6svpikcfz53wyl3qrlcbb405zlh13x0khhh
```
