---
title: "UWSGI"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/UWSGI"
license: "MIT"
updated: "2025-08-24"
revision: 25098
categories: ["Server"]
---

# UWSGI

[uWSGI](https://github.com/unbit/uwsgi) web application server for different programming languages such as Python, Perl or Ruby. Implementing the WSGI-protocol.

## Setup

Following example configuration illustrates how to serve the Python web app [Oncall](Oncall.md) usgin the uWSGI module

```nix
services.uwsgi = {
  enable = true;
  plugins = [ "python3" ];
  instance = {
    type = "emperor";
    vassals = {
      oncall = {
        type = "normal";
        env = [
          "PYTHONPATH=${pkgs.oncall.pythonPath}"
          "STATIC_ROOT=/var/lib/oncall"
        ];
        module = "oncall.app:get_wsgi_app()";
        socket = "${config.services.uwsgi.runDir}/oncall.sock";
        socketGroup = "nginx";
        immediate-gid = "nginx";
        chmod-socket = "770";
        pyargv = "${pkgs.oncall}/share/configs/config.yaml";
        buffer-size = 32768;
      };
    };
  };
};

services.nginx = {
  enable = lib.mkDefault true;
  virtualHosts."localhost".locations = {
    "/".extraConfig = "uwsgi_pass unix://${config.services.uwsgi.runDir}/oncall.sock;";
  };
};
```

The application will be available on `http://localhost`.
