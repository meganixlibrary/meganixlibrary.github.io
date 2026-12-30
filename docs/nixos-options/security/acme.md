---
title: "security.acme"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.acme"
license: "MIT"
options: 62
---

# security.acme

## `security.acme.acceptTerms`

Accept the CA's terms of service. The default provider is Let's Encrypt, you can find their ToS at <https://letsencrypt.org/repository/>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs`

Attribute set of certificates to get signed and renewed. Creates `acme-${cert}.{service,timer}` systemd units for each certificate defined here. Other services can add dependencies to those units if they rely on the certificates being present, or trigger restarts of the service if certificates get renewed.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "example.com" = {
    webroot = "/var/lib/acme/acme-challenge/";
    email = "foo@example.com";
    extraDomainNames = [ "www.example.com" "foo.example.com" ];
  };
  "bar.example.com" = {
    webroot = "/var/lib/acme/acme-challenge/";
    email = "bar@example.com";
  };
}
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.enableDebugLogs`

Whether to enable debug logging for this certificate.

**Type:** `boolean`

**Default:**

```nix
config.security.acme.defaults.enableDebugLogs
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.accountKeyType`

Key type to use for ACME account private keys. For an up to date list of supported values check the --key-type option at <https://go-acme.github.io/lego/references/ref-flags/#lego-accounts-register>.

**Type:** `string`

**Default:**

```nix
config.security.acme.defaults.accountKeyType
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.credentialFiles`

Environment variables suffixed by "\_FILE" or "\_PATH" to set for the cert's service for your selected dnsProvider. To find out what values you need to set, consult the documentation at <https://go-acme.github.io/lego/dns/> for the corresponding dnsProvider. This allows to securely pass credential files to lego by leveraging systemd credentials.

**Type:** `attribute set of absolute path`

**Default:**

```nix
config.security.acme.defaults.credentialFiles
```

**Example:**

```nix
{
  "DNSUPDATE_TSIG_SECRET_FILE" = "/run/secrets/tsig-secret-example.org";
}
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.csr`

Path to a certificate signing request to apply when fetching the certificate.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.csrKey`

Path to the private key to the matching certificate signing request.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.directory`

Directory where certificate and other state is stored.

**Type:** `string` (read only)

**Default:**

```nix
"/var/lib/acme/‹name›"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.dnsAuthoritativePropagationCheck`

Toggles lego's authoritative DNS propagation check, which is used alongside DNS-01 challenge to ensure the DNS entries required are available.

**Type:** `boolean`

**Default:**

```nix
config.security.acme.defaults.dnsAuthoritativePropagationCheck
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.dnsProvider`

DNS Challenge provider. For a list of supported providers, see the "code" field of the DNS providers listed at <https://go-acme.github.io/lego/dns/>.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.dnsProvider
```

**Example:**

```nix
"route53"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.dnsRecursivePropagationCheck`

Toggles lego's recursive DNS propagation check, which is used alongside DNS-01 challenge to ensure the DNS entries required are available.

> **Warning:** Recursive DNS queries can result in negative caching, which can break the propagation check.

**Type:** `boolean`

**Default:**

```nix
config.security.acme.defaults.dnsRecursivePropagationCheck
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.dnsResolver`

Set the resolver to use for performing recursive DNS queries. Supported: host:port. The default is to use the system resolvers, or Google's DNS resolvers if the system's cannot be determined.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.dnsResolver
```

**Example:**

```nix
"1.1.1.1:53"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.domain`

Domain to fetch certificate for (defaults to the entry name).

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.email`

Email address for account creation and correspondence from the CA. It is recommended to use the same email for all certs to avoid account creation limits.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.email
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.environmentFile`

Path to an EnvironmentFile for the cert's service containing any required and optional environment variables for your selected dnsProvider. To find out what values you need to set, consult the documentation at <https://go-acme.github.io/lego/dns/> for the corresponding dnsProvider.

**Type:** `null or absolute path`

**Default:**

```nix
config.security.acme.defaults.environmentFile
```

**Example:**

```nix
"/var/src/secrets/example.org-route53-api-token"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.extraDomainNames`

A list of extra domain names, which are included in the one certificate to be issued.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "example.org"
  "mydomain.org"
]
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.extraLegoFlags`

Additional flags to pass to both `lego run` invocations.

**Type:** `list of string`

**Default:**

```nix
config.security.acme.defaults.extraLegoFlags
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.extraLegoRenewFlags`

Additional flags to pass to the non-forced renewal `lego run` invocation.

**Type:** `list of string`

**Default:**

```nix
config.security.acme.defaults.extraLegoRenewFlags
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.extraLegoRunFlags`

Additional flags to pass to the forced obtain/reissue `lego run` invocation.

**Type:** `list of string`

**Default:**

```nix
config.security.acme.defaults.extraLegoRunFlags
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.group`

Group running the ACME client.

**Type:** `string`

**Default:**

```nix
config.security.acme.defaults.group
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.inheritDefaults`

Whether to inherit values set in `security.acme.defaults` or not.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.keyType`

Key type to use for private keys. For an up to date list of supported values check the --key-type option at <https://go-acme.github.io/lego/references/ref-flags/index.html#options>.

**Type:** `string`

**Default:**

```nix
config.security.acme.defaults.keyType
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.listenHTTP`

Interface and port to listen on to solve HTTP challenges in the form `[INTERFACE]:PORT`. If you use a port other than 80, you must proxy port 80 to this port.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.listenHTTP
```

**Example:**

```nix
":1360"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.ocspMustStaple`

Turns on the OCSP Must-Staple TLS extension. Make sure you know what you're doing! OCSP Must-Staple can be considered a legacy feature, that is no longer superted by Let's Encrypt. See:

- <https://letsencrypt.org/2024/12/05/ending-ocsp>
- <https://blog.apnic.net/2019/01/15/is-the-web-ready-for-ocsp-must-staple/>
- <https://blog.hboeck.de/archives/886-The-Problem-with-OCSP-Stapling-and-Must-Staple-and-why-Certificate-Revocation-is-still-broken.html>

**Type:** `boolean`

**Default:**

```nix
config.security.acme.defaults.ocspMustStaple
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.postRun`

Commands to run after new certificates go live. Note that these commands run as the root user.

Executed in the same directory with the new certificate.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
config.security.acme.defaults.postRun
```

**Example:**

```nix
"cp full.pem backup.pem"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.profile`

The certificate profile to choose if the CA offers multiple profiles.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.profile
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.reloadServices`

The list of systemd services to call `systemctl try-reload-or-restart` on.

**Type:** `list of string`

**Default:**

```nix
config.security.acme.defaults.reloadServices
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.renewInterval`

Systemd calendar expression when to check for renewal. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

If you reduce this from daily you might also want to adapt [`security.acme.defaults.renewJitter`](#securityacmedefaultsrenewjitter).

**Type:** `string`

**Default:**

```nix
config.security.acme.defaults.renewInterval
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.renewIntervalFailed`

Systemd time-span value when to retry a renewal in case the service has failed. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)

Let's Encrypt Failed Validation Limit allows 5 retries per hour, per account, hostname and hour. The default avoids eating them all up if something is misconfigured upon the first try.

**Type:** `string`

**Default:**

```nix
config.security.acme.defaults.renewIntervalFailed
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.renewJitter`

Maximum jitter applied to a timer to stretch its execution intervals to prevent multiple timers from firing simultaneously. See `RandomizedDelaySecs=` in [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html).

**Type:** `string`

**Default:**

```nix
config.security.acme.defaults.renewJitter
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.s3Bucket`

S3 bucket name to use for HTTP-01 based challenges. Challenges will be written to the S3 bucket.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"acme"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.server`

ACME Directory Resource URI. Defaults to Let's Encrypt's production endpoint. For testing Let's Encrypt's [staging endpoint](https://letsencrypt.org/docs/staging-environment/) should be used to avoid the rather tight rate limit on the production endpoint.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.server
```

**Example:**

```nix
"https://acme-staging-v02.api.letsencrypt.org/directory"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.validMinDays`

Minimum remaining validity before renewal in days.

If unset, the renewal time is calculated dynamically:

- for regular certificates, renewal occurs when less than one-third of the lifetime remains
- for short-lived certificates, renewal occurs when less than half of the lifetime remains

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.certs.<name>.webroot`

Where the webroot of the HTTP vhost is located. `.well-known/acme-challenge/` directory will be created below the webroot if it doesn't exist. `http://example.org/.well-known/acme-challenge/` must also be available (notice unencrypted HTTP).

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.webroot
```

**Example:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults`

Default values inheritable by all configured certs. You can use this to define options shared by all your certs. These defaults can also be ignored on a per-cert basis using the `security.acme.certs.${cert}.inheritDefaults` option.

**Type:** `submodule`

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.enableDebugLogs`

Whether to enable debug logging for this certificate.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.accountKeyType`

Key type to use for ACME account private keys. For an up to date list of supported values check the --key-type option at <https://go-acme.github.io/lego/references/ref-flags/#lego-accounts-register>.

**Type:** `string`

**Default:**

```nix
"ec256"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.credentialFiles`

Environment variables suffixed by "\_FILE" or "\_PATH" to set for the cert's service for your selected dnsProvider. To find out what values you need to set, consult the documentation at <https://go-acme.github.io/lego/dns/> for the corresponding dnsProvider. This allows to securely pass credential files to lego by leveraging systemd credentials.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "DNSUPDATE_TSIG_SECRET_FILE" = "/run/secrets/tsig-secret-example.org";
}
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.dnsAuthoritativePropagationCheck`

Toggles lego's authoritative DNS propagation check, which is used alongside DNS-01 challenge to ensure the DNS entries required are available.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.dnsProvider`

DNS Challenge provider. For a list of supported providers, see the "code" field of the DNS providers listed at <https://go-acme.github.io/lego/dns/>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"route53"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.dnsRecursivePropagationCheck`

Toggles lego's recursive DNS propagation check, which is used alongside DNS-01 challenge to ensure the DNS entries required are available.

> **Warning:** Recursive DNS queries can result in negative caching, which can break the propagation check.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.dnsResolver`

Set the resolver to use for performing recursive DNS queries. Supported: host:port. The default is to use the system resolvers, or Google's DNS resolvers if the system's cannot be determined.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1.1.1.1:53"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.email`

Email address for account creation and correspondence from the CA. It is recommended to use the same email for all certs to avoid account creation limits.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.environmentFile`

Path to an EnvironmentFile for the cert's service containing any required and optional environment variables for your selected dnsProvider. To find out what values you need to set, consult the documentation at <https://go-acme.github.io/lego/dns/> for the corresponding dnsProvider.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/src/secrets/example.org-route53-api-token"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.extraLegoFlags`

Additional flags to pass to both `lego run` invocations.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.extraLegoRenewFlags`

Additional flags to pass to the non-forced renewal `lego run` invocation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.extraLegoRunFlags`

Additional flags to pass to the forced obtain/reissue `lego run` invocation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.group`

Group running the ACME client.

**Type:** `string`

**Default:**

```nix
"acme"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.keyType`

Key type to use for private keys. For an up to date list of supported values check the --key-type option at <https://go-acme.github.io/lego/references/ref-flags/index.html#options>.

**Type:** `string`

**Default:**

```nix
"ec384"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.listenHTTP`

Interface and port to listen on to solve HTTP challenges in the form `[INTERFACE]:PORT`. If you use a port other than 80, you must proxy port 80 to this port.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
":1360"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.ocspMustStaple`

Turns on the OCSP Must-Staple TLS extension. Make sure you know what you're doing! OCSP Must-Staple can be considered a legacy feature, that is no longer superted by Let's Encrypt. See:

- <https://letsencrypt.org/2024/12/05/ending-ocsp>
- <https://blog.apnic.net/2019/01/15/is-the-web-ready-for-ocsp-must-staple/>
- <https://blog.hboeck.de/archives/886-The-Problem-with-OCSP-Stapling-and-Must-Staple-and-why-Certificate-Revocation-is-still-broken.html>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.postRun`

Commands to run after new certificates go live. Note that these commands run as the root user.

Executed in the same directory with the new certificate.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"cp full.pem backup.pem"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.profile`

The certificate profile to choose if the CA offers multiple profiles.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.reloadServices`

The list of systemd services to call `systemctl try-reload-or-restart` on.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.renewInterval`

Systemd calendar expression when to check for renewal. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

If you reduce this from daily you might also want to adapt [`security.acme.defaults.renewJitter`](#securityacmedefaultsrenewjitter).

**Type:** `string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.renewIntervalFailed`

Systemd time-span value when to retry a renewal in case the service has failed. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)

Let's Encrypt Failed Validation Limit allows 5 retries per hour, per account, hostname and hour. The default avoids eating them all up if something is misconfigured upon the first try.

**Type:** `string`

**Default:**

```nix
"900"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.renewJitter`

Maximum jitter applied to a timer to stretch its execution intervals to prevent multiple timers from firing simultaneously. See `RandomizedDelaySecs=` in [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html).

**Type:** `string`

**Default:**

```nix
"24h"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.server`

ACME Directory Resource URI. Defaults to Let's Encrypt's production endpoint. For testing Let's Encrypt's [staging endpoint](https://letsencrypt.org/docs/staging-environment/) should be used to avoid the rather tight rate limit on the production endpoint.

**Type:** `null or string`

**Default:**

```nix
"https://acme-v02.api.letsencrypt.org/directory"
```

**Example:**

```nix
"https://acme-staging-v02.api.letsencrypt.org/directory"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.validMinDays`

Minimum remaining validity before renewal in days.

If unset, the renewal time is calculated dynamically:

- for regular certificates, renewal occurs when less than one-third of the lifetime remains
- for short-lived certificates, renewal occurs when less than half of the lifetime remains

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.defaults.webroot`

Where the webroot of the HTTP vhost is located. `.well-known/acme-challenge/` directory will be created below the webroot if it doesn't exist. `http://example.org/.well-known/acme-challenge/` must also be available (notice unencrypted HTTP).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.maxConcurrentRenewals`

Maximum number of concurrent certificate generation or renewal jobs. All other jobs will queue and wait running jobs to finish. Reduces the system load of certificate generation.

Set to `0` to allow unlimited number of concurrent job runs."

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)

## `security.acme.useRoot`

Whether to use the root user when generating certs. This is not recommended for security + compatibility reasons. If a service requires root owned certificates consider following the guide on "Using ACME with services demanding root owned certificates" in the NixOS manual, and only using this as a fallback or for testing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/acme](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/acme)
