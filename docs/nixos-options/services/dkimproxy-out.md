---
title: "services.dkimproxy-out"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dkimproxy-out"
license: "MIT"
options: 6
---

# services.dkimproxy-out

## `services.dkimproxy-out.enable`

Whether to enable dkimproxy_out.

Note that a key will be auto-generated, and can be found in /var/lib/dkimproxy-out.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/dkimproxy-out.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dkimproxy-out.nix)

## `services.dkimproxy-out.domains`

List of domains DKIMproxy can sign for.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "example.org"
  "example.com"
]
```

**Declared in:** [nixos/modules/services/mail/dkimproxy-out.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dkimproxy-out.nix)

## `services.dkimproxy-out.keySize`

Size of the RSA key to use to sign outgoing emails. Note that the maximum mandatorily verified as per RFC6376 is 2048.

**Type:** `signed integer`

**Default:**

```nix
2048
```

**Declared in:** [nixos/modules/services/mail/dkimproxy-out.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dkimproxy-out.nix)

## `services.dkimproxy-out.listen`

Address:port DKIMproxy should listen on.

**Type:** `string`

**Example:**

```nix
"127.0.0.1:10027"
```

**Declared in:** [nixos/modules/services/mail/dkimproxy-out.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dkimproxy-out.nix)

## `services.dkimproxy-out.relay`

Address:port DKIMproxy should forward mail to.

**Type:** `string`

**Example:**

```nix
"127.0.0.1:10028"
```

**Declared in:** [nixos/modules/services/mail/dkimproxy-out.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dkimproxy-out.nix)

## `services.dkimproxy-out.selector`

The selector to use for DKIM key identification.

For example, if 'selector1' is used here, then for each domain 'example.org' given in `domain`, 'selector1.\_domainkey.example.org' should contain the TXT record indicating the public key is the one in /var/lib/dkimproxy-out/public.key: "v=DKIM1; t=s; p=\[THE PUBLIC KEY\]".

**Type:** `string`

**Example:**

```nix
"selector1"
```

**Declared in:** [nixos/modules/services/mail/dkimproxy-out.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/dkimproxy-out.nix)
