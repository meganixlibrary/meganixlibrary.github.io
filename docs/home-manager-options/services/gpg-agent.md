---
title: "services.gpg-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/gpg-agent.html"
license: "MIT"
options: 19
---

# services.gpg-agent

## `services.gpg-agent.enable`

Whether to enable GnuPG private key agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableExtraSocket`

Whether to enable extra socket of the GnuPG key agent (useful for GPG Agent forwarding).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableScDaemon`

Make use of the scdaemon tool. This option has the effect of enabling the ability to do smartcard operations. When disabled, this option passes `disable-scdaemon` setting to gpg-agent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableSshSupport`

Whether to use the GnuPG key agent for SSH keys.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.defaultCacheTtl`

Set the time a cache entry is valid to the given number of seconds.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.defaultCacheTtlSsh`

Set the time a cache entry used for SSH keys is valid to the given number of seconds.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.extraConfig`

Extra configuration lines to append to the gpg-agent configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  allow-emacs-pinentry
  allow-loopback-pinentry
''
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.grabKeyboardAndMouse`

Tell the pinentry to grab the keyboard and mouse. This option should in general be used to avoid X-sniffing attacks. When disabled, this option passes `no-grab` setting to gpg-agent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.maxCacheTtl`

Set the maximum time a cache entry is valid to n seconds. After this time a cache entry will be expired even if it has been accessed recently or has been set using gpg-preset-passphrase. The default is 2 hours (7200 seconds).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.maxCacheTtlSsh`

Set the maximum time a cache entry used for SSH keys is valid to n seconds. After this time a cache entry will be expired even if it has been accessed recently or has been set using gpg-preset-passphrase. The default is 2 hours (7200 seconds).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.noAllowExternalCache`

Tell Pinentry not to enable features which use an external cache for passphrases.

Some desktop environments prefer to unlock all credentials with one master password and may have installed a Pinentry which employs an additional external cache to implement such a policy. By using this option the Pinentry is advised not to make use of such a cache and instead always ask the user for the requested passphrase.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.pinentry.package`

The pinentry-gnome3 package to use. Which pinentry interface to use. If not `null`, it sets `pinentry-program` in `gpg-agent.conf`. Beware that `pinentry-gnome3` may not work on non-GNOME systems. You can fix it by adding the following to your configuration:

```nix
home.packages = [ pkgs.gcr_3 ];
```

**Type:** `null or package`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.pinentry.program`

Which program to search for in the configured `pinentry.package`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"pinentry-wayprompt"
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.sshKeys`

Which GPG keys (by keygrip) to expose as SSH keys.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)

## `services.gpg-agent.verbose`

Whether to produce verbose output.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/gpg-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gpg-agent.nix)
