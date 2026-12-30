---
title: "services.pdfding"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pdfding"
license: "MIT"
options: 21
---

# services.pdfding

## `services.pdfding.enable`

Whether to enable PdfDing service.

To use the pdfding-manage CLI, add your user to the pdfding group: users.users.\<youruser>.extraGroups = \[ "pdfding" \];

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.package`

The pdfding package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pdfding
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.allowedHosts`

Domains where PdfDing is allowed to run

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
  "localhost"
]
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.consume.enable`

Bulk PDF import from consume directory.

When enabled, administrators can create per-user directories like /var/lib/pdfding/consume/\<user_id> with permissions allowing the pdfding user to read and write. PDFs placed in these directories are automatically imported into user accounts.

PDFs are imported periodically via cronjob and successfully imported files are automatically deleted from the consume directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.consume.schedule`

The cron schedule for the consume task to trigger. The format is "minute hour day month day_of_week" Read

- https://github.com/mrmn2/PdfDing/blob/d0f21ec2f9fbee4b1a2f6b7e0e6c7ea7784ab1bc/pdfding/base/task_helpers.py#L5
- https://huey.readthedocs.io/en/latest/api.html#crontab

**Type:** `string`

**Default:**

```nix
"*/5 * * * *"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.createLocally`

Whether to create a local PostgreSQL database automatically

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.host`

PostgreSQL host

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.name`

PostgreSQL database name

**Type:** `string`

**Default:**

```nix
"pdfding"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.passwordFile`

File containing POSTGRES_PASSWORD. Consider using a secret managing scheme such as `agenix` or `sops-nix` to generate this file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/pdfding-db-password"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.port`

PostgreSQL port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.type`

Database type to use

**Type:** `one of "sqlite", "postgres"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.database.user`

PostgreSQL user

**Type:** `string`

**Default:**

```nix
"pdfding"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.envFiles`

Environment variable files

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.extraEnvironment`

Additional environment variables

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.group`

Group under which PdfDing runs

**Type:** `string`

**Default:**

```nix
"pdfding"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.gunicorn.extraArgs`

Command line arguments passed to Gunicorn server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.hostName`

Listen address for PdfDing

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"pdfding.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.openFirewall`

Open ports in the firewall for the PdfDing web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.port`

Port on which PdfDing listens

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.secretKeyFile`

File containing the Django SECRET_KEY. Consider using a secret managing scheme such as `agenix` or `sops-nix` to generate this file.

**Type:** `absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/pdfding-secret-key"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)

## `services.pdfding.user`

User account under which PdfDing runs

**Type:** `string`

**Default:**

```nix
"pdfding"
```

**Declared in:** [nixos/modules/services/web-apps/pdfding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pdfding.nix)
