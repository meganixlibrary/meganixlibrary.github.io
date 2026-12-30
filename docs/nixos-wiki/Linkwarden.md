---
title: "Linkwarden"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Linkwarden"
license: "MIT"
updated: "2026-03-24"
revision: 30932
---

# Linkwarden

[Linkwarden](https://linkwarden.app/) is a self-hosted, open-source collaborative bookmark manager to collect, read, annotate, and fully preserve what matters, all in one place.

## Configuration

There's [`services.linkwarden`](https://search.nixos.org/options?show=services.linkwarden) nixos module to setup a linkwarden instance.

#### Basic (secrets exposed)

`module.nix`
```nix
{ ... }:
{
  services.linkwarden = {
    enable = true;
    host = "127.0.0.1";
    port = 8080;
    storageLocation = "/var/lib/linkwarden";

    # both are required
    environment = {
      NEXTAUTH_SECRET = "linkwarden nextauth secret";
      POSTGRES_PASSWORD = "linkwarden postgres password";
    };
  };
}
```

> **Note:** NEXTAUTH_SECRET and POSTGRES_PASSWORD are [required](https://docs.linkwarden.app/self-hosting/installation#2-configure-the-environment-variables).

> **Security information:** This example exposes NEXTAUTH_SECRET and POSTGRES_PASSWORD publicly. Use [`services.linkwarden.secretFiles`](https://search.nixos.org/options?show=services.linkwarden.secretFiles) instead of [`services.linkwarden.environment`](https://search.nixos.org/options?show=services.linkwarden.environment) to hide your secrets. See [Linkwarden#Basic (secrets hidden)](Linkwarden.md#basic-secrets-hidden) for an example.

#### Basic (secrets hidden)

`module.nix`
```nix
{ ... }:
{
  services.linkwarden = {
    enable = true;
    host = "127.0.0.1";
    port = 8080;
    storageLocation = "/var/lib/linkwarden";

    # both are required
    secretFiles = {
      NEXTAUTH_SECRET = "/path/to/linkwarden/nextauth/secret";
      POSTGRES_PASSWORD = "/path/to/linkwarden/postgres/secret";
    };
  };
}
```

#### With Meilisearch

[Linkwarden](https://linkwarden.app/) also provides [meilisearch support](https://docs.linkwarden.app/self-hosting/installation#5-setup-meilisearch-optional):

`module.nix`
```nix
{ ... }:
{
  services = {
    linkwarden = {
      enable = true;
      host = "127.0.0.1";
      port = 8080;
      storageLocation = "/var/lib/linkwarden";

      # both are required
      secretFiles = {
        NEXTAUTH_SECRET = "/path/to/linkwarden/nextauth/secret";
        POSTGRES_PASSWORD = "/path/to/linkwarden/postgres/secret";
      };

      environment = {
        MEILI_HOST = "http://127.0.0.1:3000";
      };
    };

    meilisearch = {
      enable = true;
      listenAddress = "127.0.0.1";
      listenPort = 3000;
    };
  };
};
```

> **Security information:** There's also [`services.meilisearch.masterKeyFile`](https://search.nixos.org/options?show=services.meilisearch.masterKeyFile) to protect access to the meilisearch instance behind a key. You'll need to set the key in MEILI_MASTER_KEY for linkwarden then.

## See also

- [The official self hosting documentation](https://docs.linkwarden.app/self-hosting/installation)
