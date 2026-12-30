---
title: "nix.conf: Available settings: impure-env"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-impure-env"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: impure-env

> **Warning:** This setting is part of an [experimental feature](../../../development/experimental-features.md).
>
> To change this setting, make sure the [`configurable-impure-env` experimental feature](../../../development/experimental-features.md#configurable-impure-env) is enabled. For example, include the following in [`nix.conf`](../../conf-file.md):
>
> ```
> extra-experimental-features = configurable-impure-env
> impure-env = ...
> ```

A list of items, each in the format of:

- `name=value`: Set environment variable `name` to `value`.

If the user is trusted (see `trusted-users` option), when building a fixed-output derivation, environment variables set in this option is passed to the builder if they are listed in [`impureEnvVars`](../../../language/advanced-attributes.md#impureenvvars).

This option is useful for, e.g., setting `https_proxy` for fixed-output derivations and in a multi-user Nix installation, or setting private access tokens when fetching a private repository.

**Default:** *empty*
