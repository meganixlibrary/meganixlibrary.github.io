---
title: "services.openlinkhub"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/openlinkhub.html"
license: "MIT"
options: 20
---

# services.openlinkhub

## `services.openlinkhub.enable`

Whether to enable OpenLinkHub.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.package`

The openlinkhub package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openlinkhub
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.allowGamepad`

Whether to allow OpenLinkHub's virtual gamepad to be enabled.

Setting this to `true` will silence the associated warning, but it will not grant the required udev permissions. It is up to you as the user to supply safe access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.dashboard.enable`

Whether to enable the dashboard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.dashboard.settings`

Dashboard configuration to be merged into `dashboard.json`.

This provides the default value of `config.services.openlinkhub.extraConfigs."dashboard.json"`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  celsius = true;
  languageCode = "en_US";
  pageTitle = "OpenLinkHub WebUI";
}
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.extraConfigs`

Additional files to be written to `$XDG_CONFIG_HOME/OpenLinkHub`.

Content generated from an attrset will be merged, while other content, such as lists and lines, will be written as is, overwriting any previous data.

Null values and empty attrsets will be recursively filtered out.

**Type:** `open submodule of attribute set of (JSON value or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # merges with existing `i2c0.json`
  "database/profiles/i2c0.json" = {
    Active = true;
    Path = "/run/user/1000/OpenLinkHub/database/profiles/i2c0.json";
    Product = "Memory";
    Serial = "i2c0";
    # ...
  };
  # overwrites existing `display.json`
  "display.json" = ''
    [
      {
        "Index": 1,
        "Name": "card1-DP-1",
        "Width": 2560,
        "Height": 1440,
        "Left": false,
        "Top": false
      }
    ]
  '';
}
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.extraConfigs."config.json"`

Configuration to be written to `config.json`.

Setting this value directly will override all values inherited from `config.services.openlinkhub.settings`, including any values that `settings` inherited from other options in the module.

**Type:** `attribute set of (JSON value or strings concatenated with "\n")`

**Default:**

```nix
"config.services.openlinkhub.settings"
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.extraConfigs."dashboard.json"`

Configuration to be written to `dashboard.json`.

Setting this value directly will override all values inherited from `config.services.openlinkhub.dashboard.settings`.

**Type:** `null or (attribute set of (JSON value or strings concatenated with "\n"))`

**Default:**

```nix
with config.services.openlinkhub.dashboard;
lib.optionalAttrs enable settings;
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.memory.enable`

Whether to enable memory configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.memory.sku`

The SKU of the device.

You can find this by running `sudo dmidecode -t memory` and grepping by 'Part Number'.

See the OpenLinkHub [docs](https://github.com/jurkovic-nikola/OpenLinkHub/blob/main/docs/memory-configuration.md) for more information.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"CMT64GX5M2B5600Z40"
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.memory.smb`

The SMBus controller for the device.

You can find this by running `i2cdetect -l` and grepping by 'SMBus', with it typically being the first device from the list.

See the OpenLinkHub [docs](https://github.com/jurkovic-nikola/OpenLinkHub/blob/main/docs/memory-configuration.md) for more information.

**Type:** `null or string matching the pattern i2c-[[:digit:]]+`

**Default:**

```nix
null
```

**Example:**

```nix
"i2c-0"
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.memory.type`

Which generation the device belongs to.

You can find this by running `sudo dmidecode -t memory` and grepping by 'Type: DDR\[4-5\]'.

See the OpenLinkHub [docs](https://github.com/jurkovic-nikola/OpenLinkHub/blob/main/docs/supported-devices.md) for a full list of supported devices and their generations.

**Type:** `null or integer between 4 and 5 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings`

Configuration to be merged into `config.json`.

This provides the default value of `config.services.openlinkhub.extraConfigs."config.json"`.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  debug = false;
  logLevel = "info";
  metrics = false;
}
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.frontend`

Whether to enable the dashboard.

This is set by `config.services.openlinkhub.dashboard.enable`.

**Type:** `boolean` (read only)

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.listenAddress`

Which local address the dashboard should listen from.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"127.0.0.2"
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.listenPort`

Which port the dashboard should listen from.

**Type:** `integer between 1 and 65535 (both inclusive)`

**Default:**

```nix
27003
```

**Example:**

```nix
27004
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.memory`

Whether to enable the memory configuration.

This is set by `config.services.openlinkhub.memory.enable`.

**Type:** `boolean` (read only)

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.memorySku`

The SKU of the device.

This is set by `config.services.openlinkhub.memory.sku`.

**Type:** `null or string` (read only)

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.memorySmBus`

The SMBus controller for the device.

This is set by `config.services.openlinkhub.memory.smb`.

**Type:** `null or string` (read only)

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)

## `services.openlinkhub.settings.memoryType`

Which generation the device belongs to.

This is set by `config.services.openlinkhub.memory.type`.

**Type:** `null or integer between 4 and 5 (both inclusive)` (read only)

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/openlinkhub.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/openlinkhub.nix)
