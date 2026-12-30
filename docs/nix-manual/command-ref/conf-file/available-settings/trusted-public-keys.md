---
title: "nix.conf: Available settings: trusted-public-keys"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-trusted-public-keys"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: trusted-public-keys

A whitespace-separated list of public keys.

At least one of the following condition must be met for Nix to accept copying a store object from another Nix store (such as a [substituter](substituters.md)):

- the store object has been signed using a key in the trusted keys list
- the [`require-sigs`](require-sigs.md) option has been set to `false`
- the store URL is configured with `trusted=true`
- the store object is [content-addressed](../../../glossary.md#content-addressed-store-object)

**Default:** `cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY=`

**Deprecated alias:** `binary-cache-public-keys`
