---
title: "Binary Cache"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/binary-cache/index.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > Binary Cache"
---

# Binary Cache

The binary cache format is an interface designed for exposing a store over HTTP.

A binary cache consists of:

- A [`nix-cache-info`](nix-cache-info.md) file at the root with remote-side configuration.
- For each [store object](../../store/store-object.md):
  - A [`.narinfo`](narinfo.md) file containing the object's [metadata](../../store/store-object.md#store-object-metadata) and a (usually relative) URL to the corresponding compressed NAR.
  - A possibly-compressed [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar) containing the store object's file system data.
- For every entry in the [build trace](../../store/build-trace.md), a JSON file at `build-trace-v2/<drvBaseName>/<outputName>.doi`:
  - the path encodes the [key](../json/build-trace-entry.md#1-property-key)
  - the contents are the [value](../json/build-trace-entry.md#2-property-value).

The following [store types](../../store/types/index.md) use the binary cache format:

- [HTTP Binary Cache Store](../../store/types/http-binary-cache-store.md) — served over HTTP(S)
- [Local Binary Cache Store](../../store/types/local-binary-cache-store.md) — stored on the file system
- [S3 Binary Cache Store](../../store/types/s3-binary-cache-store.md) — stored in an AWS S3 bucket
