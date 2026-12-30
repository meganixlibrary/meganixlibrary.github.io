---
title: "programs.taskwarrior"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/taskwarrior.html"
license: "MIT"
options: 6
---

# programs.taskwarrior

## `programs.taskwarrior.enable`

Whether to enable Task Warrior.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/taskwarrior.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/taskwarrior.nix)

## `programs.taskwarrior.package`

The taskwarrior2 package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.taskwarrior2
```

**Example:**

```nix
pkgs.taskwarrior3
```

**Declared in:** [home-manager/modules/programs/taskwarrior.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/taskwarrior.nix)

## `programs.taskwarrior.colorTheme`

Either one of the default provided theme as string, or a path to a theme configuration file.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"dark-blue-256"
```

**Declared in:** [home-manager/modules/programs/taskwarrior.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/taskwarrior.nix)

## `programs.taskwarrior.config`

Key-value configuration written to `$XDG_CONFIG_HOME/task/taskrc`.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  confirmation = false;
  report.minimal.filter = "status:pending";
  report.active.columns = [ "id" "start" "entry.age" "priority" "project" "due" "description" ];
  report.active.labels  = [ "ID" "Started" "Age" "Priority" "Project" "Due" "Description" ];
  taskd = {
    certificate = "/path/to/cert";
    key = "/path/to/key";
    ca = "/path/to/ca";
    server = "host.domain:53589";
    credentials = "Org/First Last/cf31f287-ee9e-43a8-843e-e8bbd5de4294";
  };
}
```

**Declared in:** [home-manager/modules/programs/taskwarrior.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/taskwarrior.nix)

## `programs.taskwarrior.dataLocation`

Location where Task Warrior will store its data.

Home Manager will attempt to create this directory.

**Type:** `string`

**Default:**

```nix
"$XDG_DATA_HOME/task"
```

**Declared in:** [home-manager/modules/programs/taskwarrior.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/taskwarrior.nix)

## `programs.taskwarrior.extraConfig`

Additional content written at the end of `$XDG_CONFIG_HOME/task/taskrc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/taskwarrior.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/taskwarrior.nix)
