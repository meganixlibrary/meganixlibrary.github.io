---
title: "Store Types"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/store/types/index.html"
license: "LGPL-2.1-or-later"
nav: "Nix Store > Store Types"
---

# Store Types

Nix supports different types of stores:

- [Dummy Store](dummy-store.md)
- [Experimental Local Overlay Store](experimental-local-overlay-store.md)
- [Experimental SSH Store](experimental-ssh-store.md)
- [Experimental SSH Store with filesystem mounted](experimental-ssh-store-with-filesystem-mounted.md)
- [HTTP Binary Cache Store](http-binary-cache-store.md)
- [Local Binary Cache Store](local-binary-cache-store.md)
- [Local Daemon Store](local-daemon-store.md)
- [Local Store](local-store.md)
- [S3 Binary Cache Store](s3-binary-cache-store.md)
- [SSH Store](ssh-store.md)

## Store URL format

Stores are specified using a URL-like syntax. For example, the command

```console
# nix path-info --store https://cache.nixos.org/ --json \
  /nix/store/1542dip9i7k4f24y6hqgd04hmvid9hr5-coreutils-9.1
```

fetches information about a store path in the HTTP binary cache located at https://cache.nixos.org/, which is a type of store.

Store URLs can specify **store settings** using URL query strings, i.e. by appending `?name1=value1&name2=value2&...` to the URL. For instance,

```
--store ssh://machine.example.org?ssh-key=/path/to/my/key
```

tells Nix to access the store on a remote machine via the SSH protocol, using `/path/to/my/key` as the SSH private key. The supported settings for each store type are documented below.

### `auto` special URL

The special store URL `auto` causes Nix to automatically select a store as follows:

- Use the [local store](local-store.md) `/nix/store` if `/nix/var/nix` is writable by the current user.

- Otherwise, if `/nix/var/nix/daemon-socket/socket` exists, [connect to the Nix daemon listening on that socket](local-daemon-store.md).

- Otherwise, on Linux only, use the [local chroot store](local-store.md#local-chroot-store) `~/.local/share/nix/root`, which will be created automatically if it does not exist.

- Otherwise, use the [local store](local-store.md) `/nix/store`.
