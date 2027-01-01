<!--
Copyright 2026 bong-water-water-bong
SPDX-License-Identifier: Apache-2.0

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
title: 1bit engine FAQ
description: Answers about model formats, Windows Vulkan, Linux packages, memory, Lemonade and how to get support.
label: FAQ
tags: getting-started, local-llm, lemonade

# 1bit engine FAQ

## Frequently asked questions

### Where do I start?

[Choose a package](downloads.html) for your operating system. Start with a small compatible GGUF and CPU inference. Once you have a response, change one setting at a time.

### Does it run on Windows?

Yes. The RC2 x64 ZIP contains 1bit.exe, DLLs and the Vulkan backend. Extract everything. [Start a Windows server and check GPU offload](windows-gguf.html). Native Windows 11 checks included CPU, streaming, cancellation and Vulkan on Intel Iris Xe. Windows does not include the Strix Halo HRX, NPU or Loom routes.

### Which model formats can I use?

Use a supported GGUF for the general server. Architecture, quantization and device all matter. Some [NPU](npu.html) paths need prepared packs. A Loom card is tied to particular tensor layouts. Check [measured models](models.html) before downloading large files.

### Will a model fit in my RAM?

Leave room above the weight size for the OS, context cache, work buffers and other clients. On Strix Halo the CPU and integrated GPU share memory. Start with short context and a single request. See the [hardware guide](strix-halo.html).

### Do I need Lemonade?

You can run the standalone server directly. [Lemonade](lemonade.html) adds a catalogue and service interface. Linux has a bundled OneBit package. The Windows service is separate from the engine ZIP.

### How do I tell if the GPU is doing work?

Read the device placement and layer counts during model load. Seeing a driver name proves discovery only. Compare the same prompt and settings on CPU before changing backends.

### What is the licence?

The source uses Apache-2.0. Read the [binary terms](https://github.com/1bit-MONSTER/engine/blob/main/LICENSE-BINARY) and [notices](https://github.com/1bit-MONSTER/engine/blob/main/NOTICE-BINARY) for included components. Model weights carry their own terms.

### How do I get help?

[Join Discord](https://discord.gg/fa5m4Vawpa) or [open an issue](https://github.com/1bit-MONSTER/engine/issues/new). Include your OS, device, model filename, engine version and the first error. A cropped screenshot is fine. Remove API keys and private prompts.
