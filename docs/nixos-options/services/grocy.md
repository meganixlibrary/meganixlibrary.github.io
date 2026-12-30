---
title: "services.grocy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grocy"
license: "MIT"
options: 12
---

# services.grocy

## `services.grocy.enable`

Whether to enable grocy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.package`

The grocy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grocy
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.dataDir`

Home directory of the `grocy` user which contains the application's state.

**Type:** `string`

**Default:**

```nix
"/var/lib/grocy"
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.extraConfig`

These lines go at the end of config.php verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  Setting('FEATURE_FLAG_RECIPES', false);
  Setting('FEATURE_FLAG_STOCK_PRODUCT_FREEZING', false);
''
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.hostName`

FQDN for the grocy instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.nginx.enableSSL`

Whether or not to enable SSL (with ACME and let's encrypt) for the grocy vhost.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.phpfpm.settings`

Options for grocy's PHPFPM pool.

**Type:** `attribute set of (signed integer or string or boolean)`

**Default:**

```nix
{
  "pm" = "dynamic";
  "php_admin_value[error_log]" = "stderr";
  "php_admin_flag[log_errors]" = true;
  "listen.owner" = config.services.nginx.user;
  "catch_workers_output" = true;
  "pm.max_children" = "32";
  "pm.start_servers" = "2";
  "pm.min_spare_servers" = "2";
  "pm.max_spare_servers" = "4";
  "pm.max_requests" = "500";
}
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.settings.calendar.firstDayOfWeek`

Which day of the week (0=Sunday, 1=Monday etc.) should be the first day.

**Type:** `null or one of 0, 1, 2, 3, 4, 5, 6`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.settings.calendar.showWeekNumber`

Show the number of the weeks in the calendar views.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.settings.culture`

Display language of the frontend.

**Type:** `one of "bg_BG", "ca", "cs", "da", "de", "el_GR", "en", "en_GB", "es", "et_EE", "fi", "fr", "he_IL", "hu", "it", "ja", "ko_KR", "lt", "nl", "no", "pl", "pt_BR", "pt_PT", "ro_RO", "ru", "sk_SK", "sl", "sv_SE", "ta", "tr", "uk", "zh_CN", "zh_TW"`

**Default:**

```nix
"en"
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.settings.currency`

ISO 4217 code for the currency to display.

**Type:** `string`

**Default:**

```nix
"USD"
```

**Example:**

```nix
"EUR"
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)

## `services.grocy.settings.entryPage`

Specify an custom homepage if desired.

**Type:** `one of "stock", "shoppinglist", "recipes", "chores", "tasks", "batteries", "equipment", "calendar", "mealplan"`

**Default:**

```nix
"stock"
```

**Declared in:** [nixos/modules/services/web-apps/grocy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grocy.nix)
