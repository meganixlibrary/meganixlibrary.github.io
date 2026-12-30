---
title: "Using the eval-profiler"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/advanced-topics/eval-profiler.html"
license: "LGPL-2.1-or-later"
nav: "Advanced Topics > Evaluation profiler"
---

# Using the `eval-profiler`

Nix evaluator supports [evaluation](../language/evaluation.md) [profiling](https://en.wikipedia.org/wiki/Profiling_(computer_programming)) compatible with `flamegraph.pl`. The profiler samples the nix function call stack at regular intervals. It can be enabled with the [`eval-profiler`](../command-ref/conf-file/available-settings/eval-profiler.md) setting:

```console
$ nix-instantiate "<nixpkgs>" -A hello --eval-profiler flamegraph
```

Stack sampling frequency and the output file path can be configured with [`eval-profile-file`](../command-ref/conf-file/available-settings/eval-profile-file.md) and [`eval-profiler-frequency`](../command-ref/conf-file/available-settings/eval-profiler-frequency.md). By default the collected profile is saved to `nix.profile` file in the current working directory.

The collected profile can be directly consumed by `flamegraph.pl`:

```console
$ flamegraph.pl nix.profile > flamegraph.svg
```

The line information in the profile contains the location of the [call site](https://en.wikipedia.org/wiki/Call_site) position and the name of the function being called (when available). For example:

```
/nix/store/2q71fdvr4h33g9832hiriwnf20fn630l-source/pkgs/top-level/default.nix:167:5:primop import
```

Here `import` primop is called at `/nix/store/2q71fdvr4h33g9832hiriwnf20fn630l-source/pkgs/top-level/default.nix:167:5`.
