---
title: "services.journald"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.journald"
license: "MIT"
options: 19
---

# services.journald

## `services.journald.gateway.enable`

Whether to enable the HTTP gateway to the journal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-gateway.nix)

## `services.journald.gateway.merge`

Serve entries interleaved from all available journals, including other machines.

This has the same meaning as `--merge` option for [`journalctl(1)`](https://www.freedesktop.org/software/systemd/man/journalctl.html).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-gateway.nix)

## `services.journald.gateway.port`

The port to listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
19531
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-gateway.nix)

## `services.journald.gateway.system`

Serve entries from system services and the kernel.

This has the same meaning as `--system` for [`journalctl(1)`](https://www.freedesktop.org/software/systemd/man/journalctl.html).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-gateway.nix)

## `services.journald.gateway.user`

Serve entries from services for the current user.

This has the same meaning as `--user` for [`journalctl(1)`](https://www.freedesktop.org/software/systemd/man/journalctl.html).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-gateway.nix)

## `services.journald.remote.enable`

Whether to enable receiving systemd journals from the network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-remote.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-remote.nix)

## `services.journald.remote.output`

The location of the output journal.

In case the output file is not specified, journal files will be created underneath the selected directory. Files will be called `remote-hostname.journal`, where the `hostname` part is the escaped hostname of the source endpoint of the connection, or the numerical address if the hostname cannot be determined.

**Type:** `string`

**Default:**

```nix
"/var/log/journal/remote/"
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-remote.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-remote.nix)

## `services.journald.remote.port`

The port to listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
19532
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-remote.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-remote.nix)

## `services.journald.remote.settings`

Configuration in the journal-remote configuration file. See [`journal-remote.conf(5)`](https://www.freedesktop.org/software/systemd/man/journal-remote.conf.html) for available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-remote.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-remote.nix)

## `services.journald.remote.settings.Remote.Seal`

Periodically sign the data in the journal using Forward Secure Sealing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-remote.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-remote.nix)

## `services.journald.remote.settings.Remote.SplitMode`

With "host", a separate output file is used, based on the hostname of the other endpoint of a connection. With "none", only one output journal file is used.

**Type:** `one of "host", "none"`

**Default:**

```nix
"host"
```

**Example:**

```nix
"none"
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-remote.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-remote.nix)

## `services.journald.settings.Journal`

Options for the systemd journal service. See [`journald.conf(5)`](https://www.freedesktop.org/software/systemd/man/journald.conf.html) man page for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ForwardToConsole = true;
  Storage = "volatile";
  TTYPath = "/dev/tty12";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/journald.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald.nix)

## `services.journald.upload.enable`

Whether to enable uploading the systemd journal to a remote server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)

## `services.journald.upload.settings`

Configuration for journal-upload. See [`journal-upload.conf(5)`](https://www.freedesktop.org/software/systemd/man/journal-upload.conf.html) for available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)

## `services.journald.upload.settings.Upload.NetworkTimeoutSec`

When network connectivity to the server is lost, this option configures the time to wait for the connectivity to get restored.

If the server is not reachable over the network for the configured time, `systemd-journal-upload` exits. Takes a value in seconds (or in other time units if suffixed with "ms", "min", "h", etc). For details, see `systemd.time(5)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1s"
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)

## `services.journald.upload.settings.Upload.ServerCertificateFile`

SSL CA certificate in PEM format.

In contrary to what the name suggests, this option configures the client certificate sent to the remote journal server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
./server-ca.pem
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)

## `services.journald.upload.settings.Upload.ServerKeyFile`

SSL key in PEM format.

In contrary to what the name suggests, this option configures the client private key sent to the remote journal server.

This key should not be world-readable, and must be readably by the `systemd-journal` group.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
./server-key.pem
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)

## `services.journald.upload.settings.Upload.TrustedCertificateFile`

SSL CA certificate.

This certificate will be used to check the remote journal HTTPS server certificate.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
./ca
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)

## `services.journald.upload.settings.Upload.URL`

The URL to upload the journal entries to.

See the description of `--url=` option in [`systemd-journal-upload(8)`](https://www.freedesktop.org/software/systemd/man/systemd-journal-upload.html) for the description of possible values.

**Type:** `string`

**Example:**

```nix
"https://192.168.1.1"
```

**Declared in:** [nixos/modules/system/boot/systemd/journald-upload.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/journald-upload.nix)
