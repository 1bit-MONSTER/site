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
title: Run GGUF on Windows with 1bit.exe and Vulkan
description: Start a local GGUF server on Windows x64 with 1bit.exe. Stream a chat reply in PowerShell, check Vulkan GPU offload and connect a separate Lemonade service.
label: Windows GGUF
tags: windows, gguf, vulkan, lemonade

# Run a local GGUF model on Windows with 1bit.exe

The v2026.53-rc2 Windows x64 ZIP includes the engine, Vulkan backend and runtime DLLs. Start on CPU with a small compatible GGUF so you have a working configuration to compare with GPU inference.

## Start the server in PowerShell

[Download and verify the Windows ZIP](downloads.html). Extract the entire folder. Open PowerShell beside the executable and change the model path to your local file.

```powershell
.\1bit.exe --version
.\1bit.exe serve -m "C:\Models\model.gguf" --device cpu --ctx-size 4096 --port 8080
```

Leave that window open. In another PowerShell window, ask the local OpenAI-compatible API for the loaded model ID and use it in a streaming request.

```powershell
$api = "http://127.0.0.1:8080/v1"
$model = (Invoke-RestMethod "$api/models").data[0].id
$body = @{
    model = $model
    messages = @(@{ role = "user"; content = "What is the capital of France?" })
    stream = $true
    max_tokens = 64
} | ConvertTo-Json -Depth 5 -Compress
$body | curl.exe -N -H "Content-Type: application/json" --data-binary "@-" "$api/chat/completions"
```

Look for successive `data:` events. Press Ctrl+C in the client window to interrupt a long reply, then send another request. Stop the server in the first window before changing devices.

## How do I enable Vulkan GPU offload?

Run the same server command with `--device vulkan` in place of `--device cpu`. In RC2, `auto` selects CPU on Windows and the shared help omits Vulkan. Look for the selected GPU and offloaded layer count in the startup log. A listed device alone cannot establish GPU execution.

Our [native Windows test on Intel Iris Xe](https://1bit-monster-weekly-milestones.static.hf.space/2027-01-01-windows-vulkan-linux-lemonade.html) offloaded 29 of 29 layers for the test model. Placement depends on the model, driver and memory available.

## Can I use Lemonade on Windows?

Install the matching 1bit-MONSTER Lemonade service separately. Set `LEMONADE_ONEBIT_BIN` to the full path of `1bit.exe` in the service environment. Choose the `onebit` recipe and set `onebit_backend` to `cpu` or `auto`. Follow the [client guide](clients.html) for the service address and authentication. Linux users can choose [embedded Lemonade](lemonade.html).

## Troubleshooting

- **Missing DLL** — Verify the ZIP and extract a fresh copy into an empty folder. Keep the runtime libraries beside the executable.
- **Vulkan unavailable** — Confirm that your GPU driver supports Vulkan. Return to the CPU command to check the model independently.
- **No reply** — Check the server window for a load error and verify the port with `Invoke-RestMethod "$api/models"`. Include your version, GPU, driver and model filename in a [support request](https://github.com/1bit-MONSTER/engine/issues). Remove private prompts and keys.
