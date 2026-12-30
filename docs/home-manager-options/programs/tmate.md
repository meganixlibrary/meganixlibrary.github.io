---
title: "programs.tmate"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tmate.html"
license: "MIT"
options: 7
---

# programs.tmate

## `programs.tmate.enable`

Whether to enable tmate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)

## `programs.tmate.package`

The tmate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tmate
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)

## `programs.tmate.dsaFingerprint`

Tmate server EdDSA key fingerprint.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"SHA256:1111111111111111111111111111111111111111111"
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)

## `programs.tmate.extraConfig`

Additional content written at the end of `~/.tmate.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)

## `programs.tmate.host`

Tmate server address.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"tmate.io"
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)

## `programs.tmate.port`

Tmate server port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
2222
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)

## `programs.tmate.rsaFingerprint`

Tmate server RSA key fingerprint.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"SHA256:1111111111111111111111111111111111111111111"
```

**Declared in:** [home-manager/modules/programs/tmate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmate.nix)
