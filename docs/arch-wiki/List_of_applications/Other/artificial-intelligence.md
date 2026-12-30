---
title: "List of applications/Other: Artificial intelligence"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/List_of_applications/Other#Artificial_intelligence"
license: "GFDL-1.3-or-later"
categories: ["Applications", "Lists of software"]
revision: 888869
updated: "2026-10-27"
part_of: "List_of_applications/Other.md"
---

# List of applications/Other: Artificial intelligence

See also [Wikipedia:Open-source artificial intelligence](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence), [Wikipedia:Lists of open-source artificial intelligence software](https://en.wikipedia.org/wiki/Lists_of_open-source_artificial_intelligence_software), [Wikipedia:Comparison of deep learning software](https://en.wikipedia.org/wiki/Comparison_of_deep_learning_software)

## Machine learning frameworks

- **cuDNN** — NVIDIA CUDA Deep Neural Network library for high-performance GPU acceleration.
  <https://developer.nvidia.com/cudnn> || [cudnn](https://archlinux.org/packages/?name=cudnn)

- **[Fast Artificial Neural Network](https://en.wikipedia.org/wiki/Fast_Artificial_Neural_Network)** — Library for developing feedforward Artificial Neural Networks.
  <https://leenissen.dk/fann/wp/> || [fann](https://aur.archlinux.org/packages/fann/) (AUR)

- **ggml** — Lightweight tensor library for on-device LLM inference.
  <https://github.com/ggml-org/ggml> || [ggml](https://archlinux.org/packages/?name=ggml)

- **[Orange](https://en.wikipedia.org/wiki/Orange_%28software%29)** — Visual programming toolkit for data mining, ML and interactive visualization.
  <https://orange.biolab.si/> || [python-orange](https://aur.archlinux.org/packages/python-orange/) (AUR)

- **[Prolog](https://en.wikipedia.org/wiki/Prolog)** — Logic-programming language for symbolic AI and computational linguistics.
  <https://www.swi-prolog.org/> || [swi-prolog](https://archlinux.org/packages/?name=swi-prolog), [gprolog](https://aur.archlinux.org/packages/gprolog/) (AUR), [scryer-prolog](https://aur.archlinux.org/packages/scryer-prolog/) (AUR)

- **[PyTorch](https://en.wikipedia.org/wiki/PyTorch)** — Dynamic neural-network framework with strong GPU acceleration.
  <https://pytorch.org/> || [python-pytorch](https://archlinux.org/packages/?name=python-pytorch), [python-pytorch-cuda](https://archlinux.org/packages/?name=python-pytorch-cuda), [python-pytorch-opt](https://archlinux.org/packages/?name=python-pytorch-opt), [python-pytorch-opt-cuda](https://archlinux.org/packages/?name=python-pytorch-opt-cuda), [python-pytorch-rocm](https://archlinux.org/packages/?name=python-pytorch-rocm), [python-pytorch-opt-rocm](https://archlinux.org/packages/?name=python-pytorch-opt-rocm)

- **libtorch** — C++ frontend for PyTorch.
  <https://pytorch.org> || [libtorch-cuda](https://aur.archlinux.org/packages/libtorch-cuda/) (AUR), [libtorch-cpu](https://aur.archlinux.org/packages/libtorch-cpu/) (AUR), [libtorch-rocm](https://aur.archlinux.org/packages/libtorch-rocm/) (AUR)

- **mlpack** — Fast, scalable C++ ML library with Python / R / Julia / Go bindings.
  <https://mlpack.org> || [mlpack](https://aur.archlinux.org/packages/mlpack/) (AUR)

- **SentencePiece** — Unsupervised text tokenizer for neural text generation.
  <https://github.com/google/sentencepiece> || [sentencepiece](https://aur.archlinux.org/packages/sentencepiece/) (AUR) / [sentencepiece-bin](https://aur.archlinux.org/packages/sentencepiece-bin/) (AUR) (C++), [python-sentencepiece](https://aur.archlinux.org/packages/python-sentencepiece/) (AUR) / [python-sentencepiece-bin](https://aur.archlinux.org/packages/python-sentencepiece-bin/) (AUR) (Python)

- **Sentence Transformers** — Python framework for state-of-the-art sentence / text / image embeddings.
  <https://github.com/UKPLab/sentence-transformers> || [python-sentence-transformers](https://aur.archlinux.org/packages/python-sentence-transformers/) (AUR)

- **[TensorFlow](https://en.wikipedia.org/wiki/TensorFlow)** — End-to-end platform for scalable machine learning.
  <https://www.tensorflow.org/> || [python-tensorflow](https://archlinux.org/packages/?name=python-tensorflow), [python-tensorflow-cuda](https://archlinux.org/packages/?name=python-tensorflow-cuda), [python-tensorflow-opt](https://archlinux.org/packages/?name=python-tensorflow-opt), [python-tensorflow-opt-cuda](https://archlinux.org/packages/?name=python-tensorflow-opt-cuda)

- **[Theano](https://en.wikipedia.org/wiki/Theano_%28software%29)** — Python library for efficient multi-dimensional array math and deep learning.
  <http://deeplearning.net/software/theano/> || [python-theano-pymc](https://aur.archlinux.org/packages/python-theano-pymc/) (AUR)

- **[Torch](https://en.wikipedia.org/wiki/Torch_%28machine_learning%29)** — Scientific computing & ML framework for LuaJIT.
  <http://torch.ch/> || [torch7-git](https://aur.archlinux.org/packages/torch7-git/) (AUR)

## Local AI model deployment

### Inference engines

- **CTranslate2** — A C++ and Python library for efficient inference with Transformer models.
  <https://github.com/OpenNMT/CTranslate2> || [ctranslate2](https://aur.archlinux.org/packages/ctranslate2/) (AUR), [python-ctranslate2](https://aur.archlinux.org/packages/python-ctranslate2/) (AUR)

- **describeimage** — Describe images using Ollama.
  <https://github.com/ollama/ollama> || [describeimage](https://archlinux.org/packages/?name=describeimage)

- **[llama.cpp](../../Llama.cpp.md)** — A high-performance C/C++ port of Facebook's LLaMA model, optimized for local execution.
  <https://github.com/ggml-org/llama.cpp> || [llama-cpp](https://archlinux.org/packages/?name=llama-cpp) and [optional backends](https://archlinux.org/packages/?q=ggml-)

- **ik-llama.cpp** — A fork of llama.cpp with additional state-of-the-art quantized models and improved performance.
  <https://github.com/ikawrakow/ik_llama.cpp> || [ik-llama.cpp](https://aur.archlinux.org/packages/ik-llama.cpp/) (AUR), [ik-llama.cpp-cuda](https://aur.archlinux.org/packages/ik-llama.cpp-cuda/) (AUR), [ik-llama.cpp-vulkan](https://aur.archlinux.org/packages/ik-llama.cpp-vulkan/) (AUR)

- **ONNX Runtime** — High-performance scoring engine for ML models with cross-platform support.
  <https://onnxruntime.ai/> || [onnxruntime-cpu](https://archlinux.org/packages/?name=onnxruntime-cpu), [onnxruntime-cuda](https://archlinux.org/packages/?name=onnxruntime-cuda), [onnxruntime-opt-cuda](https://archlinux.org/packages/?name=onnxruntime-opt-cuda), [onnxruntime-rocm](https://archlinux.org/packages/?name=onnxruntime-rocm), [onnxruntime-opt-rocm](https://archlinux.org/packages/?name=onnxruntime-opt-rocm)

- **[Ollama](../../Ollama.md)** — A streamlined tool for creating, running, and sharing large language models locally.
  <https://ollama.com> || [ollama](https://archlinux.org/packages/?name=ollama), [ollama-cuda](https://archlinux.org/packages/?name=ollama-cuda), [ollama-rocm](https://archlinux.org/packages/?name=ollama-rocm)

- **ollama-amd-igpu** — A specialized version of Ollama optimized for AMD iGPUs, supporting Llama 3.3, DeepSeek-R1, Phi-4 and other models.
  <https://github.com/Crandel/ollama-amd-igpu> || [ollama-amd-igpu](https://aur.archlinux.org/packages/ollama-amd-igpu/) (AUR), [ollama-amd-igpu-cuda](https://aur.archlinux.org/packages/ollama-amd-igpu-cuda/) (AUR), [ollama-amd-igpu-rocm](https://aur.archlinux.org/packages/ollama-amd-igpu-rocm/) (AUR)

## AI applications

### Console

- **AICommits** — CLI that writes your git commit messages with AI.
  <https://github.com/Nutlope/aicommits> || [aicommits](https://aur.archlinux.org/packages/aicommits/) (AUR)

- **AIChat** — A versatile CLI tool for interacting with AI models, featuring REPL-like functionality, shell assistance, and support for multiple AI providers.
  <https://github.com/sigoden/aichat> || [aichat](https://archlinux.org/packages/?name=aichat)

- **AIChat NG** — An enhanced fork of AIChat with advanced features for terminal-based AI interactions.
  <https://github.com/blob42/aichat-ng> || [aichat-ng](https://aur.archlinux.org/packages/aichat-ng/) (AUR)

- **Gemini CLI** — Open-source AI agent that brings the power of Google Gemini directly into your terminal.
  <https://github.com/google-gemini/gemini-cli> || [gemini-cli](https://archlinux.org/packages/?name=gemini-cli)

- **GitHub Copilot CLI** — Official CLI interface for GitHub Copilot coding assistant.
  <https://github.com/github/copilot-cli> || [github-copilot-cli](https://aur.archlinux.org/packages/github-copilot-cli/) (AUR)

- **OpenCommit** — Auto-generate meaningful git commit messages with AI.
  <https://github.com/di-sukharev/opencommit> || [opencommit](https://aur.archlinux.org/packages/opencommit/) (AUR)

- **TLM** — Local CLI Copilot powered by Ollama.
  <https://github.com/yusufcanb/tlm> || [tlm](https://aur.archlinux.org/packages/tlm/) (AUR)

- **ShellGPT** — A productivity-focused CLI tool powered by OpenAI's ChatGPT, designed for efficient command-line workflows.
  <https://github.com/TheR1D/shell_gpt> || [shellgpt-git](https://aur.archlinux.org/packages/shellgpt-git/) (AUR)

### Graphical

- **AIOne** — An all-in-one AI desktop application that provides access to ChatGPT, Gemini, and Claude (uses system-wide Electron).
  <https://sumexxx.github.io/AIOne/> || [aione](https://aur.archlinux.org/packages/aione/) (AUR)

- **Alpaca AI** — A flexible client for Ollama, enabling local AI model usage and integration with third-party services like ChatGPT and Gemini.
  <https://github.com/Jeffser/alpaca> || [alpaca-ai](https://aur.archlinux.org/packages/alpaca-ai/) (AUR)

- **AnythingLLM** — An all-in-one AI application suite supporting Retrieval-Augmented Generation (RAG) and multi-agent workflows for Docker and desktop environments.
  <https://anythingllm.com/> || [anythingllm-desktop-bin](https://aur.archlinux.org/packages/anythingllm-desktop-bin/) (AUR)

- **BrowserOS** — An open-source agentic browser that runs AI agents locally.
  <https://github.com/browseros-ai/BrowserOS> || [browseros-bin](https://aur.archlinux.org/packages/browseros-bin/) (AUR)

- **Cherry Studio** — Desktop client for multiple LLM providers (OpenAI, Claude, LocalAI, etc.).
  <https://cherry.studio> || [cherry-studio](https://aur.archlinux.org/packages/cherry-studio/) (AUR)

- **Chatbox** — A cross-platform desktop application for interacting with GPT-4 and GPT-3.5 models via the OpenAI API.
  <https://chatboxai.app> || [chatbox-bin](https://aur.archlinux.org/packages/chatbox-bin/) (AUR)

- **ChatWise** — Fast AI chatbot desktop application.
  <https://chatwise.app/> || [chatwise](https://aur.archlinux.org/packages/chatwise/) (AUR)

- **clara-verse** — Privacy-first, client-side AI assistant WebUI for LLMs with ComfyUI integration.
  <https://github.com/badboysm890/ClaraVerse> || [clara-verse](https://aur.archlinux.org/packages/clara-verse/) (AUR)

- **GPT4All** — A lightweight solution for running large language models locally on any device.
  <https://gpt4all.io/> || [gpt4all-chat](https://aur.archlinux.org/packages/gpt4all-chat/) (AUR)

- **Jan** — An easy-to-use platform for deploying and managing AI models directly on your PC.
  <https://jan.ai/> || [jan](https://aur.archlinux.org/packages/jan/) (AUR)

- **KAIChat** — Chat interface for AI models such as Ollama.
  <https://apps.kde.org/kaichat/> || [kaichat](https://aur.archlinux.org/packages/kaichat/) (AUR)

- **Lobe Chat** — A modern, extensible chat framework for LLMs, supporting multiple AI providers, multi-modal interactions, and plugins.
  <https://github.com/lobehub/lobe-chat> || [lobe-chat](https://aur.archlinux.org/packages/lobe-chat/) (AUR)

- **LocalAI** — Free, Open Source OpenAI alternative with CPU optimizations.
  <https://github.com/mudler/LocalAI> || [local-ai](https://aur.archlinux.org/packages/local-ai/) (AUR)

- **[Mycroft](https://en.wikipedia.org/wiki/Mycroft_%28software%29)** — Intelligent personal assistant and knowledge navigator with speech recognition.
  <https://mycroft.ai/> || [mycroft-core](https://aur.archlinux.org/packages/mycroft-core/) (AUR)

- **Newelle** — AI chatbot. Advanced customization, flexible model support, and seamless integration in one assistant.
  <https://newelle.qsk.me/> || [newelle](https://aur.archlinux.org/packages/newelle/) (AUR)

- **NextChat** — A cross-platform ChatGPT client.
  <https://github.com/ChatGPTNextWeb/ChatGPT-Next-Web> || [nextchat-bin](https://aur.archlinux.org/packages/nextchat-bin/) (AUR)

- **noi-desktop** — AI-powered desktop assistant for exploration and task automation.
  <https://noi.ai> || [noi-desktop-bin](https://aur.archlinux.org/packages/noi-desktop-bin/) (AUR)

- **Open-GPT** — A ChatGPT client using the OpenAI API.
  <https://github.com/BeanDx/open-gpt/tree/main> || [open-gpt-bin](https://aur.archlinux.org/packages/open-gpt-bin/) (AUR)

- **RisuAI** — User-friendly software for LLM roleplaying with local AI models.
  <https://risuai.xyz> || [risuai-bin](https://aur.archlinux.org/packages/risuai-bin/) (AUR)

- **SillyTavern** — A feature-rich local interface for interacting with large language models (LLMs), generating images, and synthesizing speech.
  <https://sillytavern.app/> || [sillytavern-git](https://aur.archlinux.org/packages/sillytavern-git/) (AUR)

## Development tools

- **hfdownloader** — Utility to download HuggingFace Models and Datasets.
  <https://github.com/bodaay/HuggingFaceModelDownloader> || [hfdownloader-git](https://aur.archlinux.org/packages/hfdownloader-git/) (AUR)

- **Rivet** — IDE for creating complex AI agents and prompt chaining.
  <https://rivet.ironcladapp.com> || [ironclad-rivet-bin](https://aur.archlinux.org/packages/ironclad-rivet-bin/) (AUR)

- **Kiro** — Amazon's closed-source, AI-powered IDE for rapid prototyping to production.
  <https://kiro.dev/> || [kiro-ide](https://aur.archlinux.org/packages/kiro-ide/) (AUR)

- **koboldcpp** — A simple one-file way to run various GGML and GGUF models with a KoboldAI UI.
  <https://github.com/LostRuins/koboldcpp> || [koboldcpp](https://aur.archlinux.org/packages/koboldcpp/) (AUR), [koboldcpp-cuda](https://aur.archlinux.org/packages/koboldcpp-cuda/) (AUR), [koboldcpp-hipblas](https://aur.archlinux.org/packages/koboldcpp-hipblas/) (AUR)

- **llamafile** — Distribute and run LLMs with a single file.
  <https://github.com/Mozilla-Ocho/llamafile> || [llamafile](https://aur.archlinux.org/packages/llamafile/) (AUR)

- **LM Studio** — Proprietary, user-friendly interface for discovering, downloading, and running local LLMs. Based on the [Electron](../../Electron.md) platform.
  <https://lmstudio.ai/> || [lmstudio-bin](https://aur.archlinux.org/packages/lmstudio-bin/) (AUR)

- **Msty** — A simple and intuitive interface for accessing both local and online AI models.
  <https://msty.ai/> || [msty-studio-bin](https://aur.archlinux.org/packages/msty-studio-bin/) (AUR)

- **netron** — Visualizer for neural network, deep learning and machine learning models.
  <https://netron.app/> || [netron](https://aur.archlinux.org/packages/netron/) (AUR)

- **open-webui** — Extensible self-hosted AI platform with WebUI and OpenAI API support for LLM runners.
  <https://github.com/open-webui/open-webui> || [open-webui-git](https://aur.archlinux.org/packages/open-webui-git/) (AUR)

## Coding assistants

- **Crush** — A powerful terminal-based AI assistant for developers, providing intelligent coding assistance directly in your terminal.
  <https://charm.sh/crush> || [crush](https://aur.archlinux.org/packages/crush/) (AUR)

- **Goose Desktop** — An open source, extensible AI agent that goes beyond code suggestions: install, execute, edit, and test with any LLM.
  <https://github.com/block/goose> || [goose-desktop](https://aur.archlinux.org/packages/goose-desktop/) (AUR)

- **Claude Code** — An agentic coding tool that lives in your terminal.
  <https://github.com/anthropics/claude-code> || [claude-code](https://aur.archlinux.org/packages/claude-code/) (AUR)

- **codai** — AI code assistant with session-based CLI for intelligent suggestions and refactoring.
  <https://github.com/meysamhadeli/codai> || [codai](https://aur.archlinux.org/packages/codai/) (AUR)

- **CodeGPT** — A CLI written in Go language that writes git commit messages or does a code review brief for you using ChatGPT AI (gpt-4, gpt-3.5-turbo model) and automatically installs a git prepare-commit-msg hook.
  <https://github.com/appleboy/CodeGPT> || [codegpt-bin](https://aur.archlinux.org/packages/codegpt-bin/) (AUR)

- **Cursor** — Write, edit, and chat about your code with GPT.
  <https://cursor.so> || [cursor-bin](https://aur.archlinux.org/packages/cursor-bin/) (AUR)

- **opencode** — AI coding agent built for the terminal.
  <https://github.com/sst/opencode> || [opencode](https://archlinux.org/packages/?name=opencode)

- **Kiro** — An AI-powered IDE for rapid prototyping to production.
  <https://kiro.dev/> || [kiro-ide](https://aur.archlinux.org/packages/kiro-ide/) (AUR)

- **qwen-code** — CLI coding agent (fork of gemini-cli) with AI-powered code generation and assistance.
  <https://github.com/QwenLM/Qwen-Code> || [qwen-code](https://archlinux.org/packages/?name=qwen-code)

## Multimedia processing

### Image generation

- **RapidOCR** — A cross platform OCR Library based on OnnxRuntime.
  <https://github.com/RapidAI/RapidOCR> || [python-rapidocr-onnxruntime](https://aur.archlinux.org/packages/python-rapidocr-onnxruntime/) (AUR)

- **Krita AI Diffusion** — An intuitive AI-powered plugin for Krita, enabling seamless image inpainting and outpainting with optional text prompts.
  <https://github.com/Acly/krita-ai-diffusion> || [krita-ai-diffusion](https://aur.archlinux.org/packages/krita-ai-diffusion/) (AUR)

- **StabilityMatrix** — A versatile package manager for Stable Diffusion, simplifying model management and integration.
  <https://github.com/LykosAI/StabilityMatrix> || [stabilitymatrix](https://aur.archlinux.org/packages/stabilitymatrix/) (AUR)

- **Stable Diffusion C++** — Pure C/C++ implementation of Stable Diffusion for efficient inference on local machines.
  <https://github.com/leejet/stable-diffusion.cpp> || [stable-diffusion.cpp-git](https://aur.archlinux.org/packages/stable-diffusion.cpp-git/) (AUR)

- **Stable Diffusion Web UI** — Powerful web-based interface for Stable Diffusion, enabling high-quality image generation with customizable parameters.
  <https://github.com/AUTOMATIC1111/stable-diffusion-webui> || [stable-diffusion-webui-git](https://aur.archlinux.org/packages/stable-diffusion-webui-git/) (AUR)

- **Upscaler** — Enhance and enlarge images up to four times their original size, with special modes for cartoons, anime and photos.
  <https://tesk.page/upscaler/> || [upscaler](https://aur.archlinux.org/packages/upscaler/) (AUR)

- **Upscayl** — A free and open-source AI-based image upscaler, enhancing image resolution while preserving quality. Based on the [Electron](../../Electron.md) platform.
  <https://github.com/upscayl/upscayl> || [upscayl-bin](https://aur.archlinux.org/packages/upscayl-bin/) (AUR)

### Speech processing

- **Coqui TTS** — Deep learning toolkit for Text-to-Speech with support for 20+ languages.
  <https://github.com/coqui-ai/TTS> || [coqui-tts](https://aur.archlinux.org/packages/coqui-tts/) (AUR)

- **faster-whisper** — Faster Whisper transcription implementation using CTranslate2.
  <https://github.com/guillaumekln/faster-whisper> || [python-faster-whisper](https://aur.archlinux.org/packages/python-faster-whisper/) (AUR)

- **Handy** — A free, open source, and extensible speech-to-text application that works completely offline.
  <https://github.com/cjpais/Handy> || [handy](https://aur.archlinux.org/packages/handy/) (AUR)

- **MaryTTS** — Multilingual TTS synthesis platform written in Java.
  <https://marytts.github.io/> || [marytts](https://aur.archlinux.org/packages/marytts/) (AUR)

- **Piper** — A fast, local neural text-to-speech system.
  <https://github.com/rhasspy/piper> || [piper-tts](https://aur.archlinux.org/packages/piper-tts/) (AUR)

- **Sherpa-ONNX** — Speech-to-text, text-to-speech, speaker diarization, and VAD using next-gen Kaldi with onnxruntime.
  <https://github.com/k2-fsa/sherpa-onnx> || [sherpa-onnx](https://aur.archlinux.org/packages/sherpa-onnx/) (AUR)

- **shisper** — Script to generate subtitles and transcriptions using whisper.cpp.
  <https://github.com/M0Rf30/shisper> || [shisper-git](https://aur.archlinux.org/packages/shisper-git/) (AUR)

- **vibe** — Transcribe audio/video offline using OpenAI Whisper with GUI interface.
  <https://thewh1teagle.github.io/vibe/> || [vibe-bin](https://aur.archlinux.org/packages/vibe-bin/) (AUR)

- **VOICEVOX** — Japanese TTS engine with anime-style character voices.
  <https://voicevox.hiroshiba.jp/> || [voicevox-appimage](https://aur.archlinux.org/packages/voicevox-appimage/) (AUR)

- **whisper.cpp** — A C/C++ port of OpenAI's Whisper model for efficient speech recognition.
  <https://github.com/ggml-org/whisper.cpp> || [whisper-cpp](https://archlinux.org/packages/?name=whisper-cpp) and [optional backends](https://archlinux.org/packages/?q=ggml-)

- **whisper.cpp-models** — Pre-trained models for whisper.cpp in various sizes.
  <https://github.com/ggerganov/whisper.cpp> || [whisper.cpp-model-large-v3](https://aur.archlinux.org/packages/whisper.cpp-model-large-v3/) (AUR), [whisper.cpp-model-medium](https://aur.archlinux.org/packages/whisper.cpp-model-medium/) (AUR), [whisper.cpp-model-small](https://aur.archlinux.org/packages/whisper.cpp-model-small/) (AUR), [whisper.cpp-model-tiny](https://aur.archlinux.org/packages/whisper.cpp-model-tiny/) (AUR)

- **whispering** — Open-source transcription application with global speech-to-text functionality.
  <https://whispering.bradenwong.com/> || [whispering-bin](https://aur.archlinux.org/packages/whispering-bin/) (AUR)

- **wiggly-stt** — Local speech-to-text with whisper.cpp and clipboard integration.
  <https://github.com/hansp27/wiggly-stt> || [wiggly-stt](https://aur.archlinux.org/packages/wiggly-stt/) (AUR)
