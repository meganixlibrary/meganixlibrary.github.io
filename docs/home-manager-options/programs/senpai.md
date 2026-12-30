---
title: "programs.senpai"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/senpai.html"
license: "MIT"
options: 7
---

# programs.senpai

## `programs.senpai.enable`

Whether to enable senpai.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)

## `programs.senpai.package`

The senpai package to use.

**Type:** `package`

**Default:**

```nix
pkgs.senpai
```

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)

## `programs.senpai.config`

Configuration written to `$XDG_CONFIG_HOME/senpai/senpai.scfg` on Linux or on Darwin if [`xdg.enable`](../xdg.md#xdgenable) is set, otherwise `~/Library/Application Support/senpai/senpai.scfg`. For a complete list of options, see `senpai(5)`.

**Type:** `open submodule of attribute set of anything`

**Example:**

```nix
{
  address = "libera.chat:6697";
  nickname = "nicholas";
  password = "verysecurepassword";
}
```

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)

## `programs.senpai.config.address`

The address (`host[:port]`) of the IRC server. senpai uses TLS connections by default unless you specify tls option to be false. TLS connections default to port 6697, plain-text use port 6667.

UR`ircs://`, `irc://`, and `irc+insecure://` URLs are supported, in which case only the hostname and port parts will be used. If the scheme is `ircs/irc+insecure`, tls will be overridden and set to true/false accordingly.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)

## `programs.senpai.config.nickname`

Your nickname, sent with a NICK IRC message. It mustn't contain spaces or colons (:).

**Type:** `string`

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)

## `programs.senpai.config.password`

Your password, used for SASL authentication. Note that it will reside world-readable in the Nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)

## `programs.senpai.config.password-cmd`

Alternatively to providing your SASL authentication password directly in plaintext, you can specify a command to be run to fetch the password at runtime. This is useful if you store your passwords in a separate (probably encrypted) file using `gpg` or a command line password manager such as `pass` or `gopass`. If a password-cmd is provided, the value of password will be ignored and the first line of the output of `password-cmd` will be used for login.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "gopass"
  "show"
  "irc/guest"
]
```

**Declared in:** [home-manager/modules/programs/senpai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/senpai.nix)
