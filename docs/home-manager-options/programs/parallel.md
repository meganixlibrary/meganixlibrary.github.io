---
title: "programs.parallel"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/parallel.html"
license: "MIT"
options: 3
---

# programs.parallel

## `programs.parallel.enable`

Whether to enable GNU Parallel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/parallel.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/parallel.nix)

## `programs.parallel.package`

The parallel-full package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.parallel-full
```

**Declared in:** [home-manager/modules/programs/parallel.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/parallel.nix)

## `programs.parallel.will-cite`

Accept GNU Parallels citation policy: <https://www.gnu.org/software/parallel/parallel_design.html#citation-notice>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/parallel.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/parallel.nix)
