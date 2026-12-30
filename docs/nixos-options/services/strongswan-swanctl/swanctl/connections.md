---
title: "services.strongswan-swanctl.swanctl.connections"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.strongswan-swanctl.swanctl.connections"
license: "MIT"
options: 69
part_of: "services/strongswan-swanctl/swanctl.md"
---

# services.strongswan-swanctl.swanctl.connections

**Parts of this page:**

- [services.strongswan-swanctl.swanctl.connections.\<name>.children](connections/children.md): 43 options

## `services.strongswan-swanctl.swanctl.connections`

Section defining IKE connection configurations, each in its own subsection with an arbitrary yet unique name

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.aggressive`

Enables Aggressive Mode instead of Main Mode with Identity Protection. Aggressive Mode is considered less secure, because the ID and HASH payloads are exchanged unprotected. This allows a passive attacker to snoop peer identities, and even worse, start dictionary attacks on the Preshared Key.

StrongSwan default: `false`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.childless`

Use childless IKE_SA initiation (*allow*, *prefer*, *force* or *never*).

Use childless IKE_SA initiation (RFC 6023) for IKEv2, with the first CHILD_SA created with a separate CREATE_CHILD_SA exchange (e.g. to use an independent key exchange for all CHILD_SAs). Acceptable values are *allow* (the default), *prefer*, *force* and *never*. If set to *allow*, responders will accept childless IKE_SAs (as indicated via notify in the IKE_SA_INIT response) while initiators continue to create regular IKE_SAs with the first CHILD_SA created during IKE_AUTH, unless the IKE_SA is initiated explicitly without any children (which will fail if the responder does not support or has disabled this extension). The effect of *prefer* is the same as *allow* on responders, but as initiator a childless IKE_SA is initiated if the responder supports it. If set to *force*, only childless initiation is accepted in either role. Finally, setting the option to *never* disables support for childless IKE_SAs as responder.

StrongSwan default: `"allow"`

**Type:** `null or one of "allow", "prefer", "force", "never"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.dpd_delay`

Interval to check the liveness of a peer actively using IKEv2 INFORMATIONAL exchanges or IKEv1 R_U_THERE messages. Active DPD checking is only enforced if no IKE or ESP/AH packet has been received for the configured DPD delay.

StrongSwan default: `"0s"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.dpd_timeout`

Charon by default uses the normal retransmission mechanism and timeouts to check the liveness of a peer, as all messages are used for liveness checking. For compatibility reasons, with IKEv1 a custom interval may be specified; this option has no effect on connections using IKEv2.

StrongSwan default: `"0s"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.dscp`

Differentiated Services Field Codepoint to set on outgoing IKE packets for this connection. The value is a six digit binary encoded string specifying the Codepoint to set, as defined in RFC 2474.

StrongSwan default: `"000000"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.encap`

To enforce UDP encapsulation of ESP packets, the IKE daemon can fake the NAT detection payloads. This makes the peer believe that NAT takes place on the path, forcing it to encapsulate ESP packets in UDP.

Usually this is not required, but it can help to work around connectivity issues with too restrictive intermediary firewalls.

StrongSwan default: `false`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.fragmentation`

Use IKE fragmentation (proprietary IKEv1 extension or RFC 7383 IKEv2 fragmentation). Acceptable values are `yes` (the default since 5.5.1), `accept` (since versions:5.5.3), `force` and `no`.

- If set to `yes`, and the peer supports it, oversized IKE messages will be sent in fragments.
- If set to `accept`, support for fragmentation is announced to the peer but the daemon does not send its own messages in fragments.
- If set to `force` (only supported for IKEv1) the initial IKE message will already be fragmented if required.
- Finally, setting the option to `no` will disable announcing support for this feature.

Note that fragmented IKE messages sent by a peer are always processed irrespective of the value of this option (even when set to no).

StrongSwan default: `"yes"`

**Type:** `null or one of "yes", "accept", "force", "no"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.if_id_in`

XFRM interface ID set on inbound policies/SA, can be overridden by child config, see there for details.

The special value `%unique` allocates a unique interface ID per IKE_SA, which is inherited by all its CHILD_SAs (unless overridden there), beyond that the value `%unique-dir` assigns a different unique interface ID for each direction (in/out).

StrongSwan default: `"0"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.if_id_out`

XFRM interface ID set on outbound policies/SA, can be overridden by child config, see there for details.

The special value `%unique` allocates a unique interface ID per IKE_SA, which is inherited by all its CHILD_SAs (unless overridden there), beyond that the value `%unique-dir` assigns a different unique interface ID for each direction (in/out).

StrongSwan default: `"0"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.keyingtries`

Number of retransmission sequences to perform during initial connect. Instead of giving up initiation after the first retransmission sequence with the default value of `1`, additional sequences may be started according to the configured value. A value of `0` initiates a new sequence until the connection establishes or fails with a permanent error.

StrongSwan default: `1`

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local`

Section for a local authentication round. A local authentication round defines the rules how authentication is performed for the local peer. Multiple rounds may be defined to use IKEv2 RFC 4739 Multiple Authentication or IKEv1 XAuth.

Each round is defined in a section having `local` as prefix, and an optional unique suffix. To define a single authentication round, the suffix may be omitted.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.aaa_id`

Server side EAP-Identity to expect in the EAP method. Some EAP methods, such as EAP-TLS, use an identity for the server to perform mutual authentication. This identity may differ from the IKE identity, especially when EAP authentication is delegated from the IKE responder to an AAA backend.

For EAP-(T)TLS, this defines the identity for which the server must provide a certificate in the TLS exchange.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.auth`

Authentication to perform locally. `pubkey` uses public key authentication using a private key associated to a usable certificate. `psk` uses pre-shared key authentication. The IKEv1 specific `xauth` is used for XAuth or Hybrid authentication, while the IKEv2 specific `eap` keyword defines EAP authentication.

For `xauth`, a specific backend name may be appended, separated by a dash. The appropriate *xauth* backend is selected to perform the XAuth exchange. For traditional XAuth, the `xauth` method is usually defined in the second authentication round following an initial `pubkey` (or `psk`) round. Using `xauth` in the first round performs Hybrid Mode client authentication.

For `eap`, a specific EAP method name may be appended, separated by a dash. An EAP module implementing the appropriate method is selected to perform the EAP conversation.

If both peers support RFC 7427 ("Signature Authentication in IKEv2") specific hash algorithms to be used during IKEv2 authentication may be configured. To do so use `ike:` followed by a trust chain signature scheme constraint (see description of the remote section's auth keyword). For example, with `ike:pubkey-sha384-sha256` a public key signature scheme with either SHA-384 or SHA-256 would get used for authentication, in that order and depending on the hash algorithms supported by the peer. If no specific schemes are configured this way, the default is to prefer an algorithm that matches or exceeds the strength of the signature key. If no signature constraints with `ike:` prefix are configured, any signature scheme constraint (without `ike:` prefix) will also apply to IKEv2 authentication, unless this is disabled in strongswan.conf. This applies similarly for ECDSA curve constraints. If IKE-specific curve constraints are found and no certificate is explicitly configured, the curves will be used to select a suitable ECDSA private key.

To use RSASSA-PSS signatures use `rsa/pss` instead of `pubkey` or `rsa` as in e.g. `ike:rsa/pss-sha256`. If `pubkey` or `rsa` constraints are configured RSASSA-PSS signatures will only be used if enabled in strongswan.conf.

StrongSwan default: `"pubkey"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.cert`

Section for a certificate candidate to use for authentication. Certificates in `certs` are transmitted as binary blobs, these sections offer more flexibility.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.cert.<name>.file`

Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. Be aware that only the first certificate from a PEM-encoded certificate bundle is loaded.

Configure either this or `handle`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.cert.<name>.handle`

Hex-encoded CKA_ID or handle of the certificate on a token or TPM, respectively.

Configure either this or `file`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.cert.<name>.module`

Optional PKCS#11 module name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.cert.<name>.slot`

Optional slot number of the token that stores the certificate.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.certs`

List of certificate candidates to use for authentication. The certificates may use a relative path from the swanctl `x509` directory or an absolute path. Be aware that only the first end entity certificate from a PEM-encoded certificate bundle is loaded.

The certificate used for authentication is selected based on the received certificate request payloads. If no appropriate CA can be located, the first certificate is used.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.eap_id`

Client EAP-Identity to use in EAP-Identity exchange and the EAP method.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.id`

IKE identity to use for authentication round. When using certificate authentication, the IKE identity must be contained in the certificate, either as subject or as subjectAltName.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.pubkeys`

List of raw public key candidates to use for authentication. The public keys may use a relative path from the swanctl `pubkey` directory or an absolute path.

Even though multiple local public keys could be defined in principle, only the first public key in the list is used for authentication.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.round`

Optional numeric identifier by which authentication rounds are sorted. If not specified rounds are ordered by their position in the config file/vici message.

StrongSwan default: `0`

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local.<name>.xauth_id`

Client XAuth username used in the XAuth exchange.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local_addrs`

Local address(es) to use for IKE communication. Takes single IPv4/IPv6 addresses, DNS names, CIDR subnets or IP address ranges.

As initiator, the first non-range/non-subnet is used to initiate the connection from. As responder, the local destination address must match at least to one of the specified addresses, subnets or ranges.

If FQDNs are assigned they are resolved every time a configuration lookup is done. If DNS resolution times out, the lookup is delayed for that time.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.local_port`

Local UDP port for IKE communication. By default the port of the socket backend is used, which is usually `500`. If port `500` is used, automatic IKE port floating to port `4500` is used to work around NAT issues.

Using a non-default local IKE port requires support from the socket backend in use (socket-dynamic).

StrongSwan default: `500`

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.mediated_by`

The name of the connection to mediate this connection through. If given, the connection will be mediated through the named mediation connection. The mediation connection must have mediation enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.mediation`

Whether this connection is a mediation connection, that is, whether this connection is used to mediate other connections using the IKEv2 Mediation Extension. Mediation connections create no CHILD_SA.

StrongSwan default: `false`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.mediation_peer`

Identity under which the peer is registered at the mediation server, that is, the IKE identity the other end of this connection uses as its local identity on its connection to the mediation server. This is the identity we request the mediation server to mediate us with. Only relevant on connections that set mediated_by. If it is not given, the remote IKE identity of the first authentication round of this connection will be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.mobike`

Enables MOBIKE on IKEv2 connections. MOBIKE is enabled by default on IKEv2 connections, and allows mobility of clients and multi-homing on servers by migrating active IPsec tunnels.

Usually keeping MOBIKE enabled is unproblematic, as it is not used if the peer does not indicate support for it. However, due to the design of MOBIKE, IKEv2 always floats to port 4500 starting from the second exchange. Some implementations don't like this behavior, hence it can be disabled.

StrongSwan default: `true`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.over_time`

Hard IKE_SA lifetime if rekey/reauth does not complete, as time. To avoid having an IKE/ISAKMP kept alive if IKE reauthentication or rekeying fails perpetually, a maximum hard lifetime may be specified. If the IKE_SA fails to rekey or reauthenticate within the specified time, the IKE_SA gets closed.

In contrast to CHILD_SA rekeying, over_time is relative in time to the rekey_time and reauth_time values, as it applies to both.

The default is 10% of the longer of `rekey_time` and `reauth_time`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.pools`

List of named IP pools to allocate virtual IP addresses and other configuration attributes from. Each name references a pool by name from either the pools section or an external pool.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.ppk_id`

String identifying the Postquantum Preshared Key (PPK) to be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.ppk_required`

Whether a Postquantum Preshared Key (PPK) is required for this connection.

StrongSwan default: `false`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.proposals`

A proposal is a set of algorithms. For non-AEAD IKE proposals, this includes an encryption algorithm, an integrity algorithm, a pseudo-random function and a key exchange method. For AEAD proposals, instead of encryption and integrity algorithms, a combined mode algorithm is used.

With peers that support multiple IKEv2 key exchanges (RFC 9370), up to seven additional key exchanges may be negotiated. They can be configured by prefixing the algorithm keyword with **keX\_** (where X is a number between 1 and 7).

For IKEv2, multiple algorithms of the same kind can be specified in a single proposal, from which one gets selected. For IKEv1, only one algorithm per kind is allowed per proposal, more algorithms get implicitly stripped. Use multiple proposals to offer different algorithm combinations with IKEv1.

Algorithm keywords get separated using dashes. The special value *default* forms a default proposal of supported algorithms considered safe, and is usually a good choice for interoperability.

StrongSwan default: `["default"]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.pull`

If the default of yes is used, Mode Config works in pull mode, where the initiator actively requests a virtual IP. With no, push mode is used, where the responder pushes down a virtual IP to the initiating peer.

Push mode is currently supported for IKEv1, but not in IKEv2. It is used by a few implementations only, pull mode is recommended.

StrongSwan default: `true`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.rand_time`

Time range from which to choose a random value to subtract from rekey/reauth times. To avoid having both peers initiating the rekey/reauth procedure simultaneously, a random time gets subtracted from the rekey/reauth times.

The default is equal to the configured `over_time`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.reauth_time`

Time to schedule IKE reauthentication. IKE reauthentication recreates the IKE/ISAKMP SA from scratch and re-evaluates the credentials. In asymmetric configurations (with EAP or configuration payloads) it might not be possible to actively reauthenticate as responder. The IKEv2 reauthentication lifetime negotiation can instruct the client to perform reauthentication.

Reauthentication is disabled by default. Enabling it can usually result in short connection interruptions, even when using make-before-break reauthentication, which is now the default. However, they are significantly shorter than when using the legacy break-before-make approach.

StrongSwan default: `"0s"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.rekey_time`

IKE rekeying refreshes key material using a Diffie-Hellman exchange, but does not re-check associated credentials. It is supported in IKEv2 only, IKEv1 performs a reauthentication procedure instead.

With the default value IKE rekeying is scheduled every 4 hours, minus the configured rand_time. If a reauth_time is configured, rekey_time defaults to zero, disabling rekeying; explicitly set both to enforce rekeying and reauthentication.

StrongSwan default: `"4h"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote`

Section for a remote authentication round. A remote authentication round defines the constraints how the peers must authenticate to use this connection. Multiple rounds may be defined to use IKEv2 RFC 4739 Multiple Authentication or IKEv1 XAuth.

Each round is defined in a section having `remote` as prefix, and an optional unique suffix. To define a single authentication round, the suffix may be omitted.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.auth`

Authentication to expect from remote. See the local section's auth keyword description about the details of supported mechanisms.

To require specific signature schemes in the trustchain for the remote side, specify the key type followed by one or more accepted hash algorithms (e.g. `pubkey-sha256-sha512` or `ecdsa-sha384`). For EdDSA, ML-DSA and composite keys use `identity` as hash algorithm (e.g. `ed25519-identity`, `mldsa87-identity`, `mldsa65+ed25519-identity` or `MLDSA87_ED448-identity`). See `pki --gen` for a list of supported composite key types. To require a specific public key strength for RSA or ECDSA, specify the key type followed by the minimum strength in bits (e.g. `ecdsa-384` or `rsa-3072-ecdsa-384`). Note that this does not enforce the key type/signature scheme if no hash is specified after the strength. To restrict the elliptic curves accepted for ECDSA public keys in the trustchain, append one or more curve names or OIDs to an `ecdsa` key type (for example `ecdsa-p256-sha256`, `ecdsa-1.3.36.3.3.2.8.1.1.11-sha384` or `ecdsa-p384-brainpoolP384r1-sha384`). Again, without hash algorithm, this does not enforce the signature scheme (i.e. curves will only be enforced if ECDSA was used in the trustchain). Multiple curves may be specified as alternatives. Names are matched case-insensitive and support the aliases documented for `pki --gen`. However, hyphenated aliases like `p-256` cannot be used here because dashes separate constraints.

Unless disabled in strongswan.conf, or explicit IKEv2 signature constraints are configured (refer to the description of the local section's auth keyword for details), such signature schemes are also applied as constraints against IKEv2 signature authentication schemes used by the remote side. This similarly applies to ECDSA curve constraints, which may be specified with the `ike:` prefix to restrict the curves allowed for IKEv2 ECDSA authentication. And as with signature schemes, if no such IKE-specific curve constraints are configured and not disabled globally, regular curve constraints are applied to the IKEv2 authentication as well.

To require RSASSA-PSS signatures use `rsa/pss` instead of `pubkey` or `rsa` as in e.g. `rsa/pss-sha256`. If `pubkey` or `rsa` constraints are configured RSASSA-PSS signatures will only be accepted if enabled in strongswan.conf.

To specify trust chain constraints for EAP-(T)TLS, append a colon to the EAP method, followed by the key type/size and hash algorithm as discussed above (e.g. `eap-tls:ecdsa-384-sha384`).

StrongSwan default: `"pubkey"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.ca_id`

Identity in CA certificate to accept for authentication. The specified identity must be contained in one (intermediate) CA of the remote peer trustchain, either as subject or as subjectAltName. This has the same effect as specifying `cacerts` to force clients under a CA to specific connections; it does not require the CA certificate to be available locally, and can be received from the peer during the IKE exchange.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cacert`

Section for a CA certificate to accept for authentication. Certificates in *cacerts* are transmitted as binary blobs, these sections offer more flexibility.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cacert.<name>.file`

Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. Be aware that only the first certificate from a PEM-encoded certificate bundle is loaded.

Configure either this or `handle`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cacert.<name>.handle`

Hex-encoded CKA_ID or handle of the certificate on a token or TPM, respectively.

Configure either this or `file`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cacert.<name>.module`

Optional PKCS#11 module name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cacert.<name>.slot`

Optional slot number of the token that stores the certificate.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cacerts`

Comma separated list of CA certificates to accept for authentication. The certificates may use a relative path from the swanctl `x509ca` directory or an absolute path. Be aware that only the first CA certificate from a PEM-encoded certificate bundle is loaded.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cert`

Section for a certificate to accept for authentication. Certificates in `certs` are transmitted as binary blobs, these sections offer more flexibility.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cert.<name>.file`

Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. Be aware that only the first certificate from a PEM-encoded certificate bundle is loaded.

Configure either this or `handle`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cert.<name>.handle`

Hex-encoded CKA_ID or handle of the certificate on a token or TPM, respectively.

Configure either this or `file`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cert.<name>.module`

Optional PKCS#11 module name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cert.<name>.slot`

Optional slot number of the token that stores the certificate.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.cert_policy`

List of certificate policy OIDs the peer's certificate must have. OIDs are specified using the numerical dotted representation.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.certs`

Comma separated list of certificates to accept for authentication. The certificates may use a relative path from the swanctl `x509` directory or an absolute path. Be aware that only the first end entity certificate from a PEM-encoded certificate bundle is loaded.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.eap_id`

Identity to use as peer identity during EAP authentication. If set to `%any` the EAP-Identity method will be used to ask the client for an EAP identity.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.groups`

Authorization group memberships to require. The peer must prove membership to at least one of the specified groups. Group membership can be certified by different means, for example by appropriate Attribute Certificates or by an AAA backend involved in the authentication.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.id`

IKE identity to expect for authentication round. When using certificate authentication, the IKE identity must be contained in the certificate, either as subject or as subjectAltName.

StrongSwan default: `"%any"`

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.pubkeys`

List of raw public keys to accept for authentication. The public keys may use a relative path from the swanctl `pubkey` directory or an absolute path.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.revocation`

Certificate revocation policy for CRL or OCSP revocation.

- A `strict` revocation policy fails if no revocation information is available, i.e. the certificate is not known to be unrevoked.
- `ifuri` fails only if a CRL/OCSP URI is available, but certificate revocation checking fails, i.e. there should be revocation information available, but it could not be obtained.
- The default revocation policy `relaxed` fails only if a certificate is revoked, i.e. it is explicitly known that it is bad.

StrongSwan default: `"relaxed"`

**Type:** `null or one of "strict", "ifuri", "relaxed"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote.<name>.round`

Optional numeric identifier by which authentication rounds are sorted. If not specified rounds are ordered by their position in the config file/vici message.

StrongSwan default: `0`

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote_addrs`

Remote address(es) to use for IKE communication. Takes single IPv4/IPv6 addresses, DNS names, CIDR subnets or IP address ranges.

As initiator, the first non-range/non-subnet is used to initiate the connection to. As responder, the initiator source address must match at least to one of the specified addresses, subnets or ranges.

If FQDNs are assigned they are resolved every time a configuration lookup is done. If DNS resolution times out, the lookup is delayed for that time. To initiate a connection, at least one specific address or DNS name must be specified.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.remote_port`

Remote UDP port for IKE communication. If the default of port `500` is used, automatic IKE port floating to port `4500` is used to work around NAT issues.

StrongSwan default: `500`

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.send_cert`

Send certificate payloads when using certificate authentication.

- With the default of `ifasked` the daemon sends certificate payloads only if certificate requests have been received.
- `never` disables sending of certificate payloads altogether,
- `always` causes certificate payloads to be sent unconditionally whenever certificate authentication is used.

StrongSwan default: `"ifasked"`

**Type:** `null or one of "always", "never", "ifasked"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.send_certreq`

Send certificate request payloads to offer trusted root CA certificates to the peer. Certificate requests help the peer to choose an appropriate certificate/private key for authentication and are enabled by default. Disabling certificate requests can be useful if too many trusted root CA certificates are installed, as each certificate request increases the size of the initial IKE packets.

StrongSwan default: `true`

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.unique`

Connection uniqueness policy to enforce. To avoid multiple connections from the same user, a uniqueness policy can be enforced.

- The value `never` does never enforce such a policy, even if a peer included INITIAL_CONTACT notification messages,
- whereas `no` replaces existing connections for the same identity if a new one has the INITIAL_CONTACT notify.
- `keep` rejects new connection attempts if the same user already has an active connection,
- `replace` deletes any existing connection if a new one for the same user gets established.

To compare connections for uniqueness, the remote IKE identity is used. If EAP or XAuth authentication is involved, the EAP-Identity or XAuth username is used to enforce the uniqueness policy instead.

On initiators this setting specifies whether an INITIAL_CONTACT notify is sent during IKE_AUTH if no existing connection is found with the remote peer (determined by the identities of the first authentication round). Unless set to `never` the client will send a notify.

StrongSwan default: `"no"`

**Type:** `null or one of "no", "never", "keep", "replace"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.version`

IKE major version to use for connection.

- 1 uses IKEv1 aka ISAKMP,
- 2 uses IKEv2 (the default).
- A connection using 0 accepts both IKEv1 and IKEv2 as responder, and initiates the connection actively with IKEv2.

StrongSwan default: `2`

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.connections.<name>.vips`

List of virtual IPs to request in IKEv2 configuration payloads or IKEv1 Mode Config. The wildcard addresses `0.0.0.0` and `::` request an arbitrary address, specific addresses may be defined. The responder may return a different address, though, or none at all.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)
