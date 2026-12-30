---
title: "OpenID Connect (OIDC)"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/OpenID_Connect_(OIDC)"
license: "MIT"
updated: "2026-12-28"
revision: 36134
aliases: ["OpenID Connect"]
---

# OpenID Connect (OIDC)

[OpenID Connect](https://openid.net/) (OIDC) is a standard for authentication and authorization built on top of [OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1).

It allows for [Single Sign On](https://en.wikipedia.org/wiki/Single_sign-on) (SSO) and it consolidate users in a single place, similar to LDAP. Unlike LDAP, you can have SSO, Multi-Factor Authentication, Passkeys, and more.

Nowadays, it's the industry standard.

[Review the specification](https://openid.net/specs/openid-connect-core-1_0-final.html)

OIDC can be divided in 2 parts

1. **Identity Providers (IdP)**: Servers that hold the users. For example: Google or Github are IdPs, which you can use to log-in into an app. At the same time, you can run your own IdP, and connect your applications to it.
2. **OIDC Client**: Services that speak the protocol, and once configured, they can connect to an IdP.

## Identity Providers

This is a list of some of the open source IdP available in nixos. If listed, then it's available, at least, as a package.

| Name | nixos module | Language | Wiki | TOTP | Passkeys | LDAP | PAM |
|---|---|---|---|---|---|---|---|
| [Zitadel](https://zitadel.com/) | `services.zitadel` | Go | [Zitadel](Zitadel.md) | ✅ | ✅ | ✅ | ❌ |
| [Keycloak](https://www.keycloak.org) | `services.keycloak` | Java | [Keycloak](Keycloak.md) | ✅ | ✅ | ✅ | ❌ |
| [Kanidm](https://kanidm.com/) | `services.kanidm` | Rust | | ✅ | ✅ | ✅ | ✅ |
| [Dex](https://dexidp.io/) | `services.dex` | Go | | ❌\* | ❌\* | ✅ | ❌ |
| [Tinyauth](https://tinyauth.app/) | `services.tinyauth` | Go | | ✅ | ❌ | ✅ | ❌ |
| [Rauthy](https://sebadob.github.io/rauthy/) | | Rust | | ❌ | ✅ | ❌ | ✅ |
| [Authentik](https://goauthentik.io/) | [nix-community/authentik-nix](https://github.com/nix-community/authentik-nix) | Go | | ✅ | ✅ | ✅ | ✅ |
| [PocketID](https://pocket-id.org/) | `services.pocket-id` | Go | [Pocket ID](Pocket_ID.md) | ❌ | ✅ | ✅ | ❌ |

TODO: Complete unknowns❓

\\\* Dex is more like an OIDC proxy, it can support if you configure other provider, but the built in doesn't seem to support
