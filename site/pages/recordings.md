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
title: 1bit OS live USB boot and installation videos
description: Two screen recordings show the RC2 live console, Secure Boot status, disk selection and installation in an isolated Strix Halo virtual machine.
label: VM recordings
tags: 1bit-os, strix-halo, getting-started

# Watch 1bit OS boot and install

These silent recordings show the [public v2026.53-rc2 image](https://github.com/1bit-MONSTER/engine/releases/tag/v2026.53-rc2) in a disposable QEMU/KVM guest on Strix Halo. We shortened waits and added captions. The guest had no network or accelerator passthrough. The missing-device and network messages are expected in this setup.

## Boot the live USB

<video controls playsinline preload="metadata" aria-label="RC2 live USB boot in a VM" poster="assets/video/1bit-os-v2026.53-rc2-live-poster.jpg" src="assets/video/1bit-os-v2026.53-rc2-live.mp4"></video>

[Download the boot recording](assets/video/1bit-os-v2026.53-rc2-live.mp4)

**What to look for** — At 0:06 the default boot entry loads Puppy Linux. At 0:14 the console shows LIVE and Secure Boot enabled. At 0:20 Lemonade starts on the guest. Before connecting a real machine to a network, review [authentication and client access](clients.html).

## Install on a disposable disk

**The installer erases the entire target.** Back up your data and confirm the disk size and identity. The device name below belongs to this VM. Read the [installation guide](install.html) before choosing a disk.

<video controls playsinline preload="metadata" aria-label="RC2 installation on an empty virtual disk" poster="assets/video/1bit-os-v2026.53-rc2-install-poster.jpg" src="assets/video/1bit-os-v2026.53-rc2-install.mp4"></video>

[Download the installation recording](assets/video/1bit-os-v2026.53-rc2-install.mp4)

**What to look for** — Choose option 5. At 0:10 the installer refuses the current USB and lists an empty 60 GB virtual disk. At 0:17 the operator confirms the destination. At 0:23 the countdown offers a final chance to cancel. At 0:34 the installer reports INSTALLED. Remove the boot medium before starting the installed system.

The recordings cover setup only. See [measured model results](models.html) for inference on physical hardware.
