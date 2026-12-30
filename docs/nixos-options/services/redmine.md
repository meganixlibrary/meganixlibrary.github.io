---
title: "services.redmine"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.redmine"
license: "MIT"
options: 28
---

# services.redmine

## `services.redmine.enable`

Whether to enable Redmine, a project management web application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.package`

The redmine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.redmine
```

**Example:**

```nix
redmine.override { ruby = pkgs.ruby_3_4; }
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.address`

IP address Redmine should bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.breezy`

Whether to enable bazaar integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.cvs`

Whether to enable cvs integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.ghostscript`

Whether to enable exporting Gant diagrams as PDF.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.git`

Whether to enable git integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.imagemagick`

Whether to enable exporting Gant diagrams as PNG.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.mercurial`

Whether to enable Mercurial integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.minimagick_font_path`

MiniMagick font path

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/run/current-system/sw/share/X11/fonts/LiberationSans-Regular.ttf"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.pandoc`

Whether to enable pandoc integration for previewing LibreOffice and Microsoft Office documents.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.components.subversion`

Whether to enable Subversion integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"redmine"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/redmine-dbpassword"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.socket`

Path to the unix socket file to use for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
/run/mysqld/mysqld.sock
```

**Example:**

```nix
"/run/mysqld/mysqld.sock"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.type`

Database engine to use.

**Type:** `one of "mysql2", "postgresql", "sqlite3"`

**Default:**

```nix
"mysql2"
```

**Example:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"redmine"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.extraEnv`

Extra configuration in additional_environment.rb.

See <https://svn.redmine.org/redmine/trunk/config/additional_environment.rb.example> for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  config.logger.level = Logger::DEBUG
''
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.group`

Group under which Redmine is ran.

**Type:** `string`

**Default:**

```nix
"redmine"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.plugins`

Set of plugins.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  redmine_env_auth = builtins.fetchurl {
    url = "https://github.com/Intera/redmine_env_auth/archive/0.6.zip";
    sha256 = "0yyr1yjd8gvvh832wdc8m3xfnhhxzk2pk3gm2psg5w9jdvd6skak";
  };
}
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.port`

Port on which Redmine is ran.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.settings`

Redmine configuration (`configuration.yml`). Refer to <https://guides.rubyonrails.org/action_mailer_basics.html#action-mailer-configuration> for details.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  email_delivery = {
    delivery_method = "smtp";
    smtp_settings = {
      address = "mail.example.com";
      port = 25;
    };
  };
}
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.stateDir`

The state directory, logs and plugins are stored here.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/redmine"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.themes`

Set of themes.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dkuk-redmine_alex_skin = builtins.fetchurl {
    url = "https://bitbucket.org/dkuk/redmine_alex_skin/get/1842ef675ef3.zip";
    sha256 = "0hrin9lzyi50k4w2bd2b30vrf1i4fi1c0gyas5801wn8i7kpm9yl";
  };
}
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)

## `services.redmine.user`

User under which Redmine is ran.

**Type:** `string`

**Default:**

```nix
"redmine"
```

**Declared in:** [nixos/modules/services/misc/redmine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redmine.nix)
