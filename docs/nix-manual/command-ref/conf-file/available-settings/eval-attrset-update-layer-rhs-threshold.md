---
title: "nix.conf: Available settings: eval-attrset-update-layer-rhs-threshold"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-eval-attrset-update-layer-rhs-threshold"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: eval-attrset-update-layer-rhs-threshold

Tunes the maximum size of an attribute set that, when used as a right operand in an [attribute set update expression](../../../language/operators.md#update), uses a more space-efficient linked-list representation of attribute sets.

Setting this to larger values generally leads to less memory allocations, but may lead to worse evaluation performance.

A value of `0` disables this optimization completely.

This is an advanced performance tuning option and typically should not be changed. The default value is chosen to balance performance and memory usage. On 32 bit systems where memory is scarce, the default is a large value to reduce the amount of allocations.

**Default:** `16`
