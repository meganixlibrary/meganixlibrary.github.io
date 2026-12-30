---
title: "services.nvme-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nvme-rs"
license: "MIT"
options: 19
---

# services.nvme-rs

## `services.nvme-rs.enable`

Whether to enable nvme-rs, a monitoring service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.package`

The nvme-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nvme-rs
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings`

Configuration for nvme-rs in TOML format. See the config.toml example for all available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.check_interval_secs`

Check interval in seconds

**Type:** `signed integer`

**Default:**

```nix
3600
```

**Example:**

```nix
86400
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email`

Email notification configuration

**Type:** `null or (open submodule of (TOML value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.from`

Sender email address

**Type:** `string`

**Example:**

```nix
"nvme-monitor@example.com"
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.smtp_password_file`

File containing SMTP password

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/smtp-password"
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.smtp_port`

SMTP server port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
587
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.smtp_server`

SMTP server address

**Type:** `string`

**Default:**

```nix
"smtp.gmail.com"
```

**Example:**

```nix
"mail.example.com"
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.smtp_username`

SMTP username

**Type:** `string`

**Example:**

```nix
"your-email@gmail.com"
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.to`

Recipient email address

**Type:** `string`

**Example:**

```nix
"admin@example.com"
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.email.use_tls`

Use TLS for SMTP connection

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds`

Threshold configuration for NVMe monitoring

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds.error_threshold`

Error count warning threshold

**Type:** `signed integer`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds.spare_warning`

Available spare warning threshold (%)

**Type:** `signed integer`

**Default:**

```nix
50
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds.temp_critical`

Temperature critical threshold (°C)

**Type:** `signed integer`

**Default:**

```nix
65
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds.temp_warning`

Temperature warning threshold (°C)

**Type:** `signed integer`

**Default:**

```nix
55
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds.wear_critical`

Wear critical threshold (%)

**Type:** `signed integer`

**Default:**

```nix
50
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)

## `services.nvme-rs.settings.thresholds.wear_warning`

Wear warning threshold (%)

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/system/nvme-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/nvme-rs.nix)
