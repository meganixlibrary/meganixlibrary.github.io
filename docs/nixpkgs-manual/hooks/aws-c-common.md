---
title: "aws-c-common"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#aws-c-common"
license: "MIT"
---

# `aws-c-common`

This hook exposes its own [CMake](cmake.md) modules by setting [`CMAKE_MODULE_PATH`](https://cmake.org/cmake/help/latest/variable/CMAKE_MODULE_PATH.html) through [the `cmakeFlags` variable](cmake.md#cmakeflags) to the nonstandard `$out/lib/cmake` directory, as a workaround for [an upstream bug](https://github.com/awslabs/aws-c-common/issues/844).
