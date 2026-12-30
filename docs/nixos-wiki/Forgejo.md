---
title: "Forgejo"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Forgejo"
license: "MIT"
updated: "2026-12-29"
revision: 36145
categories: ["Applications", "Web Applications", "Server", "NixOS Manual"]
---

# Forgejo

| Forgejo | *Free and open-source software forge Application* |
|---|---|
| **Initial release** | 15 December 2022 |
| **Latest release** | 15.0.12; 18 November 2026 17.0.2; 18 November 2026 |
| **Platform(s)** | Cross-platform |
| **Language(s)** | Go, JavaScript |
| **Website** | <https://forgejo.org/> |
| **Bug tracker** | <https://codeberg.org/forgejo/forgejo/issues> |
| **Documentation** | <https://forgejo.org/docs/latest/> |

[Forgejo](https://forgejo.org/) is a lightweight free and open-source [software forge](https://en.wikipedia.org/wiki/Software_forge). It was forked from [Gitea](Gitea.md).

This article extends the documentation in the [NixOS manual](https://nixos.org/manual/nixos/stable/#module-forgejo).

## Usage

NixOS provides a module for easily setting-up a Forgejo server, here is an example of typical usage with some optional features:

- Use Nginx to enable easy https configuration
- You can choose what database you want to use (postgres in this example)
- Support for [git-lfs](https://git-lfs.com/)
- Disabling registrations for personal servers
- Support for Actions, similar to Github Actions
- Support for sending email notifications
- No exposed secrets in the nix store, see [Comparison of secret managing schemes](Comparison_of_secret_managing_schemes.md) and choose one

```nixos
{ lib, pkgs, config, ... }:
let
  cfg = config.services.forgejo;
  srv = cfg.settings.server;
in
{
  services.nginx = {
    virtualHosts.${srv.DOMAIN} = {
      forceSSL = true;
      enableACME = true;
      extraConfig = ''
        client_max_body_size 512M;
      '';
      locations."/".proxyPass = "http://localhost:${toString srv.HTTP_PORT}";
    };
  };

  services.forgejo = {
    enable = true;
    database.type = "postgres";
    # Enable support for Git Large File Storage
    lfs.enable = true;
    settings = {
      server = {
        DOMAIN = "git.example.com";
        # You need to specify this to remove the port from URLs in the web UI.
        ROOT_URL = "https://${srv.DOMAIN}/";
        HTTP_PORT = 3000;
      };
      # You can temporarily allow registration to create an admin user.
      service.DISABLE_REGISTRATION = true;
      # Add support for actions, based on act: https://github.com/nektos/act
      actions = {
        ENABLED = true;
        DEFAULT_ACTIONS_URL = "github";
      };
      # Sending emails is completely optional
      # You can send a test email from the web UI at:
      # Profile Picture > Site Administration > Configuration >  Mailer Configuration
      mailer = {
        ENABLED = true;
        SMTP_ADDR = "mail.example.com";
        FROM = "noreply@${srv.DOMAIN}";
        USER = "noreply@${srv.DOMAIN}";
      };
    };
    secrets = {
      mailer.PASSWD = config.age.secrets.forgejo-mailer-password.path;
    };
  };

  age.secrets.forgejo-mailer-password = {
    file = ../secrets/forgejo-mailer-password.age;
    mode = "400";
    owner = "forgejo";
  };
}
```

## Setting up OpenSSH integration

If you plan to use SSH keys for authenticating your git usage, there's a little extra configuration to be done to set that up:

`/etc/nixos/configuration.nix`
```nix
{ config, lib, ... }: let
  inherit (lib.lists) head;
in {
  ...
  services = {
    forgejo.settings.server.SSH_PORT = head config.services.openssh.ports;
  };
  ...
}
```

If `services.openssh.settings.AllowUsers` is configured, ensure you add the `forgejo` user to that list to allow SSH access.

## Actions Runner

According to the [documentation](https://forgejo.org/docs/latest/admin/actions/#forgejo-runner) the `Forgejo runner` is:

> A daemon that fetches workflows to run from a Forgejo instance, executes them, sends back with the logs and ultimately reports its success or failure.

In order to use Actions, you will need to setup at least one Runner. You can use your server, another machine or both as runners. To register a runners you will need to generate a token. <https://forgejo.org/docs/latest/user/actions/#forgejo-runner>

You can create a server-wide Runner by going to *Profile Picture > Site Administration > Actions > Runners > Create new Runner.* Store your token in your [secrets management system](Comparison_of_secret_managing_schemes.md) of choice, then add the following to the configuration of the machine to be used as a runner:

```nixos
{ pkgs, config, ... }: {
  # Configure a single host local runner with default package set access
  services.forgejo-runner = {
    package = pkgs.forgejo-runner;
    instances.default = {
      enable = true;
      runtimes.host = true;
      settings.runner.labels = [
        # Native Execution on the Host
        "native:host"

        # Assuming Docker has been setup on the host machine
        "ubuntu-latest:docker://node:16-bullseye"
        "ubuntu-22.04:docker://node:16-bullseye"
        "ubuntu-20.04:docker://node:16-bullseye"
        "ubuntu-18.04:docker://node:16-buster"
      ];
      secrets.server.connections."forgejo".token_url = "/var/lib/forgejo/forgejoToken.key"; # Path to forgejo runner key file provided by forgejo.
      settings.server.connections.forgejo = {
        url = "https://localhost:3000"; # Forgejo Instance URL
        uuid = "aaaaaaaa-bbbbbbbbbb-cccccccccc-ddddddd"; # UUID of forgejo runner instance
      };
    };
  };
};
```

If you are going to use Docker containers inside your jobs (Docker-in-Docker), you may need to set `settings.container.docker_host` inside the `instances.<name>` block. Possible values and security considerations are available in the [Forgejo Runner documentation](https://forgejo.org/docs/latest/admin/actions/docker-access/).

## Backups

The `services.forgejo.dump` abstraction that used `forgejo dump` should not be used anymore and has been removed from NixOS unstable and the upcoming NixOS 27.05 release. You are free to use various other more generic backup abstractions like `services.restic` or `services.borgbackup`.

Forgejo stores its data in `services.forgejo.stateDir`, which defaults to `/var/lib/forgejo`, and the database it is configured to use. The default `services.forgejo.database = "sqlite3"` will be just another file in `/var/lib/forgejo`. PostgreSQL and MySQL/MariaDB need additional steps to dump the Forgejo database. The now removed `forgejo dump` did dump the database, but the resulting SQL dump sometimes had issues, which prevented you from successfully restoring the dump.

It is best to `systemctl stop forgejo.service` before each backup to ensure a consistent backup.

The files in `/var/lib/forgejo/data/indexers` and `/var/lib/forgejo/data/repo-archive` don't need to be backed upped, since they can easily be recomputed on restore. Also see <https://forgejo.org/docs/latest/admin/setup/backup/> .

## Ensure users

Using the following snippet, you can declaratively ensure these users will always exist:

```nixos
sops.secrets.forgejo-admin-password.owner = "forgejo";
systemd.services.forgejo.preStart = let
  adminCmd = "${lib.getExe cfg.package} admin user";
  pwd = config.sops.secrets.forgejo-admin-password;
  user = "joe"; # Note, Forgejo doesn't allow creation of an account named "admin"
in ''
  ${adminCmd} create --admin --email "root@localhost" --username ${user} --password "$(tr -d '\n' < ${pwd.path})" || true
  ## uncomment this line to change an admin user which was already created
  # ${adminCmd} change-password --username ${user} --password "$(tr -d '\n' < ${pwd.path})" || true
'';
```

You may remove the `--admin` flag to create only a regular user. The `|| true` is necessary, so the snippet does not fail if the user already exists.

Naturally, instead of sops, you may use any file or secret manager, as explained above.

## Adding a custom theme to Forgejo

Its possible to [customize the CSS styles and HTML templates of Forgejo](https://forgejo.org/docs/latest/contributor/customization/) declaratively using Nix. This example shows how to create a basic theme, set it as the default theme, and modify the home template:

`/etc/nixos/forgejo/default.nix`
```nix
{ config, pkgs, lib, ... }: {
  ...
  systemd.tmpfiles.rules = [
    "d '${config.services.forgejo.customDir}/templates' - forgejo forgejo - -"
    "d '${config.services.forgejo.customDir}/public' - forgejo forgejo - -"
    "d '${config.services.forgejo.customDir}/public/assets' - forgejo forgejo - -"
    "d '${config.services.forgejo.customDir}/public/assets/css' - forgejo forgejo - -"
    "C+ '${config.services.forgejo.customDir}/public/assets/css/theme-custom.css' - forgejo forgejo - ${
      ./theme-custom.css
    }"
    "C+ '${config.services.forgejo.customDir}/templates/home.tmpl' - forgejo forgejo - ${
      ./home.tmpl
    }"
  ];

  forgejo.settings.ui = {
    DEFAULT_THEME = "custom";
    THEMES = "forgejo-auto,forgejo-light,forgejo-dark,custom";
  };
  ...
}
```

`/etc/nixos/forgejo/theme-custom.css`
```css
@import url('https://fonts.googleapis.com/css2?family=Space+Mono&display=swap');
@import "./theme-forgejo-auto.css";

:root {
    --fonts-override: "Space Mono";
}
```

`/etc/nixos/forgejo/home.tmpl`
```gotmpl
{{template "base/head" .}}
<div role="main" aria-label="{{if .IsSigned}}{{ctx.Locale.Tr "dashboard"}}{{else}}{{ctx.Locale.Tr "home"}}{{end}}" class="page-content home">
	<div class="tw-mb-8 tw-px-8">
		<div class="center">
			<div class="hero">
				<h1 class="ui icon header title">
					Forgejo hosted on NixOS!
				</h1>
			</div>
		</div>
	</div>
</div>
{{template "base/footer" .}}
```

## See also

- [Gitlab](Gitlab.md), a web application offers git repository management, code reviews, issue tracking, activity feeds and wikis.
- [Gitea](Gitea.md), a web app, Git development repository and project management.
