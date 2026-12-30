---
title: "services.jupyter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jupyter"
license: "MIT"
options: 20
---

# services.jupyter

## `services.jupyter.enable`

Whether to enable Jupyter development server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.package`

The jupyter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3.pkgs.jupyter
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.command`

Which command the service runs. Note that not all jupyter packages have all commands, e.g. `jupyter lab` isn't present in the `notebook` package.

**Type:** `string`

**Default:**

```nix
"jupyter notebook"
```

**Example:**

```nix
"jupyter lab"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.extraEnvironmentVariables`

Extra environment variables to be set in the runtime context of jupyter notebook

**Type:** `attribute set of (null or (list of (signed integer or string or absolute path)) or signed integer or string or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PLAYWRIGHT_BROWSERS_PATH = "${pkgs.playwright-driver.browsers}";
  PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS = "true";
}
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.extraPackages`

Extra packages to be available in the jupyter runtime environment

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.python3.pkgs.nbconvert
  pkgs.python3.pkgs.playwright
]
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.group`

Name of the group used to run the jupyter service. Use this if you want to create a group of users that are able to view the notebook directory's content.

**Type:** `string`

**Default:**

```nix
"jupyter"
```

**Example:**

```nix
"users"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.ip`

IP address Jupyter will be listening on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels`

Declarative kernel config.

Kernels can be declared in any language that supports and has the required dependencies to communicate with a jupyter server. In python's case, it means that ipykernel package must always be included in the list of packages of the targeted environment.

**Type:** `null or (attribute set of (open submodule of (JSON value)))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  python3 = let
    env = (pkgs.python3.withPackages (pythonPackages: with pythonPackages; [
            ipykernel
            pandas
            scikit-learn
          ]));
  in {
    displayName = "Python 3 for machine learning";
    argv = [
      "${env.interpreter}"
      "-m"
      "ipykernel_launcher"
      "-f"
      "{connection_file}"
    ];
    language = "python";
    logo32 = "${env.sitePackages}/ipykernel/resources/logo-32x32.png";
    logo64 = "${env.sitePackages}/ipykernel/resources/logo-64x64.png";
    extraPaths = {
      "cool.txt" = pkgs.writeText "cool" "cool content";
    };
  };
}
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.argv`

Command and arguments to start the kernel.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "{customEnv.interpreter}"
  "-m"
  "ipykernel_launcher"
  "-f"
  "{connection_file}"
]
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.displayName`

Name that will be shown to the user.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Python 3"
"Python 3 for Data Science"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.env`

Environment variables to set for the kernel.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  OMP_NUM_THREADS = "1";
}
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.extraPaths`

Extra paths to link in kernel directory

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
"{ examples = ${env.sitePack}/IRkernel/kernelspec/kernel.js"; }
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.language`

Language of the environment. Typically the name of the binary.

**Type:** `string`

**Example:**

```nix
"python"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.logo32`

Path to 32x32 logo png.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${env.sitePackages}/ipykernel/resources/logo-32x32.png"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.kernels.<name>.logo64`

Path to 64x64 logo png.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${env.sitePackages}/ipykernel/resources/logo-64x64.png"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.notebookConfig`

Raw jupyter config. Please use the password configuration option to set a password instead of passing it in here.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.notebookDir`

Root directory for notebooks.

**Type:** `string`

**Default:**

```nix
"~/"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.password`

Password to use with notebook. Can be generated following: <https://jupyter-server.readthedocs.io/en/stable/operators/public-server.html#preparing-a-hashed-password>

**Type:** `string`

**Example:**

```nix
"argon2:$argon2id$v=19$m=10240,t=10,p=8$48hF+vTUuy1LB83/GzNhUg$J1nx4jPWD7PwOJHs5OtDW8pjYK2s0c1R3rYGbSIKB54"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.port`

Port number Jupyter will be listening on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8888
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)

## `services.jupyter.user`

Name of the user used to run the jupyter service. For security reason, jupyter should really not be run as root. If not set (jupyter), the service will create a jupyter user with appropriate settings.

**Type:** `string`

**Default:**

```nix
"jupyter"
```

**Example:**

```nix
"aborsu"
```

**Declared in:** [nixos/modules/services/development/jupyter/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyter/default.nix)
