---
title: "nix.conf: Available settings: system"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-system"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: system

The system type of the current Nix installation. Nix only builds a given [store derivation](../../../glossary.md#store-derivation) locally when its `system` attribute equals any of the values specified here or in [`extra-platforms`](extra-platforms.md).

The default value is set when Nix itself is compiled for the system it will run on. The following system types are widely used, as Nix is actively supported on these platforms:

- `x86_64-linux`
- `x86_64-darwin`
- `i686-linux`
- `aarch64-linux`
- `aarch64-darwin`
- `armv6l-linux`
- `armv7l-linux`

In general, you do not have to modify this setting. While you can force Nix to run a Darwin-specific `builder` executable on a Linux machine, the result would obviously be wrong.

This value is available in the Nix language as [`builtins.currentSystem`](../../../language/builtins/currentsystem-string.md) if the [`eval-system`](eval-system.md) configuration option is set as the empty string.

**Default:** `x86_64-linux`
