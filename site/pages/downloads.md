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
title: Download 1bit for Windows and Linux
description: Choose a package for Windows x64, Linux or Strix Halo. Verify the signed manifest and start a local model.
label: Downloads
tags: getting-started, local-llm, lemonade

# Choose your download

[Stable v2026.52](https://github.com/1bit-MONSTER/engine/releases/latest) is the default update channel. [v2026.53-rc2](https://github.com/1bit-MONSTER/engine/releases/tag/v2026.53-rc2) adds the native Windows engine and Arch package. The links below are for RC2.

| Platform | Download | First step |
|---|---|---|
| Windows x64 | [Portable ZIP](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-windows-x64.zip) | Extract the whole folder |
| Ubuntu or Debian | [DEB](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-engine_2026.53.rc2_amd64.deb) | Open the local package with APT |
| Fedora or openSUSE | [RPM](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-engine-2026.53.rc2-1.x86_64.rpm) | Use DNF or Zypper |
| Arch Linux | [Package](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-engine-2026.53rc2-1-x86_64.pkg.tar.zst) | Use pacman with the local file |
| Linux x86-64 | [Portable archive](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-engine-2026.53.rc2-linux-x86_64.tar.zst) | Extract to a separate folder |
| Lemonade on Linux | [Embedded OneBit](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/lemonade-onebit-v2026.53-rc2-linux-x86_64.tar.zst) | Keep the bundled service and engine together |
| Strix Halo | [Puppy Linux image](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-os-v2026.53-rc2.img.zst) | [Read the USB guide](install.html) before writing a disk |
| Developers | [Signed source](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/1bit-v2026.53-rc2-signed-source.tar) | Initialize pinned submodules separately |

## Check the download

Get the [manifest](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/distribution-SHA256SUMS) and [signature](https://github.com/1bit-MONSTER/engine/releases/download/v2026.53-rc2/distribution-SHA256SUMS.sig). Follow the [release verification instructions](https://github.com/1bit-MONSTER/engine/releases/tag/v2026.53-rc2) with the independently trusted release-v3 key. Compare the full package hash to the authenticated list. Stop if any check fails.

## Windows x64

[Follow the Windows GGUF walkthrough](windows-gguf.html) to check CPU placement, stream a reply or try Vulkan.

In PowerShell, open the folder containing the extracted DLLs and executable. Replace the model path with your own GGUF.

```powershell
.\1bit.exe --version
.\1bit.exe serve -m "C:\Models\model.gguf" --device cpu --ctx-size 4096 --port 8080
```

Check the model list at `http://127.0.0.1:8080/v1/models`. Stop your test with Ctrl+C. On a supported device with a Vulkan driver, replace `--device cpu` with `--device vulkan`. RC2's shared help omits that option. On Windows, auto selects CPU.

The ZIP includes the native engine. For Lemonade, install the matching service separately and point `LEMONADE_ONEBIT_BIN` at the full path of `1bit.exe` in the service environment. Use the `onebit` recipe.

## Linux x86-64

For the portable archive, start in the extraction directory.

```sh
./opt/1bit/engine/1bit serve -m /path/to/model.gguf --device cpu --ctx-size 4096 --port 8080
```

For embedded [Lemonade](lemonade.html), run `./lemonade-onebit-v2026.53-rc2/lemond-onebit` from its own extraction folder. Check the [client guide](clients.html) for service URLs and authentication.

## Before upgrading

Save the configuration and previous package. Keep the stable installation on separate media when testing 1bit OS. The [release notes](https://github.com/1bit-MONSTER/engine/releases/tag/v2026.53-rc2) explain rollback and known limitations.

**Qwen4 on Loom** — Keep the bundled card on checkpoint `252c8a4e`. The newer `e1bd2361` layout can trigger GPU resets. Keep hash verification enabled.
