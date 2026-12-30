---
title: "services.cloudflared"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cloudflared"
license: "MIT"
options: 25
---

# services.cloudflared

## `services.cloudflared.enable`

Whether to enable Cloudflare Tunnel client daemon (formerly Argo Tunnel).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.package`

The cloudflared package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cloudflared
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.certificateFile`

Account certificate file, necessary to create, delete and manage tunnels. It can be obtained by running `cloudflared login`.

Note that this is **necessary** for a fully declarative set up, as routes can not otherwise be created outside of the Cloudflare interface.

See [Cert.pem](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/tunnel-useful-terms/#certpem) for information about the file, and [Tunnel permissions](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/do-more-with-tunnels/local-management/tunnel-permissions/) for a comparison between the account certificate and the tunnel credentials file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels`

Cloudflare tunnels.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "00000000-0000-0000-0000-000000000000" = {
    credentialsFile = "/tmp/test";
    default = "http_status:404";
    ingress = {
      "*.domain1.com" = {
        service = "http://localhost:80";
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.certificateFile`

Account certificate file, necessary to create, delete and manage tunnels. It can be obtained by running `cloudflared login`.

Note that this is **necessary** for a fully declarative set up, as routes can not otherwise be created outside of the Cloudflare interface.

See [Cert.pem](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/tunnel-useful-terms/#certpem) for information about the file, and [Tunnel permissions](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/do-more-with-tunnels/local-management/tunnel-permissions/) for a comparison between the account certificate and the tunnel credentials file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.credentialsFile`

Credential file.

See [Credentials file](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/tunnel-useful-terms/#credentials-file).

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.default`

Catch-all service if no ingress matches.

See `service`.

**Type:** `string`

**Example:**

```nix
"http_status:404"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.edgeIPVersion`

Specifies the IP address version (IPv4 or IPv6) used to establish a connection between `cloudflared` and the Cloudflare global network.

The value `auto` relies on the host operating system to determine which IP version to select. The first IP version returned from the DNS resolution of the region lookup will be used as the primary set. In dual IPv6 and IPv4 network setups, `cloudflared` will separate the IP versions into two address sets that will be used to fallback in connectivity failure scenarios.

See [Tunnel run parameters](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/configure-tunnels/cloudflared-parameters/run-parameters/#edge-ip-version).

**Type:** `one of "auto", "4", "6"`

**Default:**

```nix
"4"
```

**Example:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.ingress`

Ingress rules.

See [Ingress rules](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/configuration/local-management/ingress/).

**Type:** `attribute set of (string or (submodule))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "*.anotherone.com" = "http://localhost:80";
  "*.domain.com" = "http://localhost:80";
}
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.caPool`

Path to the certificate authority (CA) for the certificate of your origin. This option should be used only if your certificate is not signed by Cloudflare.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.connectTimeout`

Timeout for establishing a new TCP connection to your origin server. This excludes the time taken to establish TLS, which is controlled by [tlsTimeout](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/configuration/local-management/ingress/#tlstimeout).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.disableChunkedEncoding`

Disables chunked transfer encoding. Useful if you are running a WSGI server.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.httpHostHeader`

Sets the HTTP `Host` header on requests sent to the local service.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.keepAliveConnections`

Maximum number of idle keepalive connections between Tunnel and your origin. This does not restrict the total number of concurrent connections.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
100
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.keepAliveTimeout`

Timeout after which an idle keepalive connection can be discarded.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1m30s"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.noHappyEyeballs`

Disable the “happy eyeballs” algorithm for IPv4/IPv6 fallback if your local network has misconfigured one of the protocols.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.noTLSVerify`

Disables TLS verification of the certificate presented by your origin. Will allow any certificate from the origin to be accepted.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.originServerName`

Hostname that `cloudflared` should expect from your origin server certificate.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.proxyAddress`

`cloudflared` starts a proxy server to translate HTTP traffic into TCP when proxying, for example, SSH or RDP. This configures the listen address for that proxy.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.proxyPort`

`cloudflared` starts a proxy server to translate HTTP traffic into TCP when proxying, for example, SSH or RDP. This configures the listen port for that proxy. If set to zero, an unused port will randomly be chosen.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.proxyType`

`cloudflared` starts a proxy server to translate HTTP traffic into TCP when proxying, for example, SSH or RDP. This configures what type of proxy will be started. Valid options are:

- `""` for the regular proxy
- `"socks"` for a SOCKS5 proxy. Refer to the [tutorial on connecting through Cloudflare Access using kubectl](https://developers.cloudflare.com/cloudflare-one/tutorials/kubectl/) for more information.

**Type:** `null or one of "", "socks"`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.tcpKeepAlive`

The timeout after which a TCP keepalive packet is sent on a connection between Tunnel and the origin server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.originRequest.tlsTimeout`

Timeout for completing a TLS handshake to your origin server, if you have chosen to connect Tunnel to an HTTPS server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10s"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.protocol`

Specifies the protocol used to establish a connection between `cloudflared` and the Cloudflare global network.

The value `auto` lets `cloudflared` choose the protocol (currently QUIC, falling back to HTTP/2). Set to `http2` to work around QUIC/UDP connectivity issues, such as restrictive firewalls, broken UDP path MTU, or QUIC interop bugs. Set to `quic` to force QUIC.

See [Tunnel run parameters](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/configure-tunnels/cloudflared-parameters/run-parameters/#protocol).

**Type:** `one of "auto", "http2", "quic"`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"http2"
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)

## `services.cloudflared.tunnels.<name>.warp-routing.enabled`

Enable warp routing.

See [Connect from WARP to a private network on Cloudflare using Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/tutorials/warp-to-tunnel/).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/cloudflared.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflared.nix)
