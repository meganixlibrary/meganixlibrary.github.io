---
title: "Opencode"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Opencode"
license: "MIT"
updated: "2026-12-24"
revision: 36124
categories: ["Applications", "CLI Applications"]
---

# Opencode

[OpenCode](https://opencode.ai/) is an open-source coding agent, offering access to paid subscription or free models subscription and the possibility to configure self-hosted services such as [Ollama](Ollama.md).

## Setup

To configure a local Ollama moel in OpenCode using [Home-Manager](Home_Manager.md), following example config can be used. Where as `https://ollama-gpu.example.org/v1` is the Ollama-endpoint and `qwen3.8:27b` the model to use.

```nix
programs.opencode = {
  enable = true;
  settings = {
    share = "disabled";
    shell = "bash";
    providers = {
      "ollama-gpu" = {
        package = "aisdk:@ai-sdk/openai-compatible";
        settings.baseURL = "https://ollama-gpu.example.org/v1";
        models.qwen38 = {
          modelID = "qwen3.8:27b";
          name = "Qwen3.8 (GPU)";
          capabilities.tools = true;
          limit = {
            context = 256000;
            output = 25600;
          };
          variants = [
            {
              id = "none";
              settings.reasoningEffort = "none";
            }
            {
              id = "low";
              settings.reasoningEffort = "low";
            }
            {
              id = "medium";
              settings.reasoningEffort = "medium";
            }
            {
              id = "xhigh";
              settings.reasoningEffort = "xhigh";
            }
          ];
        };
      };
    };
  };
};
```
