---
title: "Redmine"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Redmine"
license: "MIT"
updated: "2022-11-06"
revision: 10202
categories: ["Guide", "Applications"]
---

# Redmine

[Redmine](https://redmine.org/) ([wikipedia:en:Redmine](https://en.wikipedia.org/wiki/en:Redmine)) is available as a [module](NixOS_modules.md).

## configuration examples

#### minimal configuration

```nix
# system.stateVersion = "22.05";

  services.redmine.enable = true;

  networking.firewall.allowedTCPPorts = [ 3000 ];
```

unencrypted http (only)

<http://hostName.domain.tld:3000>

#### basic configuration

```nix
# system.stateVersion = "22.05";

# networking.hostName = "redmine";
# networking.domain = "domain.tld";

  services.redmine.enable = true;

  services.nginx.enable = true;
# services.nginx.recommendedOptimisation = true;
#  services.nginx.recommendedGzipSettings = true;

# services.nginx.recommendedProxySettings = true;
  services.nginx.virtualHosts."${config.networking.fqdn}" = {
    locations."/" = {
      proxyPass = "http://127.0.0.1:3000";
    };
    forceSSL = true;
    enableACME = true;
  };
# services.nginx.recommendedTlsSettings = true;
  security.acme.defaults.email = "acme@${config.networking.domain}";
  security.acme.acceptTerms = true;

#  networking.firewall.allowedTCPPorts = [ 80 443 3000 ];
  networking.firewall.allowedTCPPorts = [ 80 443 ];
```

<https://redmine.domain.tld>

## login

(first you have to) login in as the initial account

this initial account is having highest privileges

<https://redmine.domain.tld/login>

**Login**

*admin*

**Password**

*admin*

`Login`

(redmine forces you to) change the password

<https://redmine.domain.tld/my/password>
