---
title: "services.elasticsearch-curator"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.elasticsearch-curator"
license: "MIT"
options: 5
---

# services.elasticsearch-curator

## `services.elasticsearch-curator.enable`

Whether to enable elasticsearch curator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/elasticsearch-curator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/elasticsearch-curator.nix)

## `services.elasticsearch-curator.actionYAML`

curator action.yaml file contents, alternatively use curator-cli which takes a simple action command

**Type:** `strings concatenated with "\n"`

**Example:**

```nix
''
  ---
  actions:
    1:
      action: delete_indices
      description: >-
        Delete indices older than 45 days (based on index name), for logstash-
        prefixed indices. Ignore the error if the filter does not result in an
        actionable list of indices (ignore_empty_list) and exit cleanly.
      options:
        ignore_empty_list: True
        disable_action: False
      filters:
      - filtertype: pattern
        kind: prefix
        value: logstash-
      - filtertype: age
        source: name
        direction: older
        timestring: '%Y.%m.%d'
        unit: days
        unit_count: 45
''
```

**Declared in:** [nixos/modules/services/search/elasticsearch-curator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/elasticsearch-curator.nix)

## `services.elasticsearch-curator.hosts`

a list of elasticsearch hosts to connect to

**Type:** `list of string`

**Default:**

```nix
[
  "localhost"
]
```

**Declared in:** [nixos/modules/services/search/elasticsearch-curator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/elasticsearch-curator.nix)

## `services.elasticsearch-curator.interval`

The frequency to run curator, a systemd.time such as 'hourly'

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/search/elasticsearch-curator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/elasticsearch-curator.nix)

## `services.elasticsearch-curator.port`

the port that elasticsearch is listening on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9200
```

**Declared in:** [nixos/modules/services/search/elasticsearch-curator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/elasticsearch-curator.nix)
