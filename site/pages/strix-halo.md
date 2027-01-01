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
title: Local models on AMD Strix Halo
description: Run a model on the Radeon 8060S or XDNA 2 NPU in the Ryzen AI MAX+ 395. Compare hardware paths and boot 1bit OS.
label: Strix Halo guide
tags: getting-started, local-llm, lemonade

# Local models on AMD Strix Halo

The Ryzen AI MAX+ 395 combines a CPU, Radeon 8060S integrated GPU and XDNA 2 NPU. Our test system has 128 GB of shared memory. The best device depends on your model and workload.

## Choose a starting point

- **Keep your current OS.** Use a [Linux package](downloads.html) and start on CPU to check the model.
- **Run the appliance.** [Boot 1bit OS](install.html) from a spare USB drive. Back up the target first. Writing the image erases that drive.
- **Use an existing app.** Point your [client](clients.html) at [Lemonade](lemonade.html). Select a listed model and verify its route.

## Compare devices

| Route | What to check |
|---|---|
| Radeon 8060S | [HRX](hrx.html) handles supported GPU workloads. A qualified Loom card can run its matching checkpoint. |
| XDNA 2 NPU | Check [pack requirements](npu.html) and model coverage before choosing the NPU. |
| CPU | Use the same model and prompt for a baseline. Measure prompt processing separately from generation. |

**Qwen4 warning** — Stay on the bundled Loom card’s `252c8a4e` checkpoint. The `e1bd2361` tensor layouts can trigger GPU resets.

## Read the results

Compare [model measurements](models.html) using the same revision, quantization, prompt length, context and concurrency. Free memory, swap and thermal limits can change performance. Stop if a device faults or memory pressure grows.

See the [hardware wiki](https://github.com/1bit-MONSTER/engine/wiki) for detailed measurements and the [release notes](https://github.com/1bit-MONSTER/engine/releases/tag/v2026.53-rc2) for the exact test boundaries.

## How to compare performance

Start with the same checkpoint, quantization, context length and backend. Compare prompt processing and token generation separately. Include the prompt length, output length and number of warm runs when sharing results.

The [AMD benchmark tables and downloadable CSVs](https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones) cover GPU memory, NPU batching and energy per response. Use the [model catalogue](https://huggingface.co/1bit-MONSTER) to match the format to your hardware.
