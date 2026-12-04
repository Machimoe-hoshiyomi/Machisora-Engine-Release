<div align="center">

# MACHISORA ENGINE

**Your desktop. Your assistant. Your choice of AI.**

A hybrid local and cloud AI assistant for Windows, with an Android companion.

![Release](https://img.shields.io/github/v/release/Machimoe-hoshiyomi/Machisora-Engine-Release?style=for-the-badge&color=5865F2)
![Windows](https://img.shields.io/badge/Windows-Desktop-0078D4?style=for-the-badge&logo=windows)
![Android](https://img.shields.io/badge/Android-Mobile-3DDC84?style=for-the-badge&logo=android&logoColor=white)
![AI](https://img.shields.io/badge/AI-Local%20%2B%20Cloud-8257E5?style=for-the-badge)

**[Download latest release](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/latest) · [Release history](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases) · [Report a bug](https://forms.gle/arzF1DTwA8Aimizh8)**

*Developed by Caeloria Studio*

</div>

---

## Overview

Machisora Engine brings AI assistance closer to everyday computing. Rather than relying exclusively on a cloud chatbot, it combines a Windows desktop assistant, an Android companion, and configurable AI backends to support different devices and workflows.

The project is designed around practical assistance, flexible hardware requirements, and offline-friendly local inference.

## Features

| Capability | Description |
| --- | --- |
| Hybrid AI | Choose between supported local Qwen models and cloud-powered GPT-4o mini. |
| Desktop integration | Discover and launch installed applications through the Windows assistant. |
| Document assistance | Browse and read supported local documents within the assistant's available tools. |
| Coding assistance | Explain, analyze, and suggest improvements to code. |
| Android companion | Mobile AI assistance with OCR capabilities. |
| Account system | Sign in through the Machisora account system. |
| Flexible performance | Select model configurations appropriate for your device. |

Local inference can operate without an internet connection once the necessary model and runtime are available. Cloud AI and online account services require connectivity.

## AI configurations

| Platform | Configuration | Model | Context |
| --- | --- | --- | --- |
| Windows | Low | Qwen 4B Instruct | 2,048 |
| Windows | Low Full | Qwen 4B Instruct | 8,192 |
| Windows | High | Qwen3 8B | 4,096 / 8,192 |
| Android | Light | Qwen 0.5B Instruct | — |
| Android | Heavy | Qwen 4B Instruct | — |
| Cloud | Online | GPT-4o mini | Provider-dependent |

### Hardware guidance

- **Windows:** 4 GB RAM is the intended lower-end target; 8 GB or more is recommended for a more stable experience. Larger local models may require substantially more memory. NVIDIA CUDA acceleration or CPU inference may be available depending on configuration.
- **Android Light:** Target devices with 4–6 GB RAM.
- **Android Heavy:** Target devices with 8–12 GB RAM.

These are configuration targets, not guarantees of performance on every device.

## Getting started

1. Visit the [latest release](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/latest).
2. Download the appropriate Windows installer or Android APK from the release assets.
3. Install the application and select a suitable AI configuration.
4. Follow any model or runtime setup instructions included with the release.

On Android, installing an APK outside an app store may require permission to install unknown apps. Download only from trusted official release sources.

## Windows command examples

| Command | Purpose |
| --- | --- |
| `help` | Display available commands |
| `ping` | Check assistant responsiveness |
| `open notepad` | Launch Notepad |
| `apps` | List discovered applications |
| `apps unknown` | List unrecognized application entries |
| `refresh apps` | Refresh the application index |
| `find` | Search for an application |
| `choose <idx>` | Select a matching result |
| `cancel` | Cancel the current selection |

## Development direction

- Improve stability, localization, and desktop interaction.
- Refine local AI performance across hardware tiers.
- Expand account-based synchronization and cross-device workflows.
- Incorporate feedback from real-world usage.

Roadmap items are planned improvements, not promises of currently available functionality.

## Feedback & support

Found a bug or unexpected behavior? Please submit a report through the [Machisora bug report form](https://forms.gle/arzF1DTwA8Aimizh8).

Include your platform, application version, AI configuration, steps to reproduce, and relevant screenshots or error messages. Avoid including passwords, API keys, or other sensitive information.

## About this repository

This is the public distribution repository for Machisora Engine. It provides release downloads and product information; it is not the application source-code repository.

## Credits

**Caeloria Studio — Created by Machan**

| Team member | Contribution |
| --- | --- |
| Machan | Project lead, architecture, primary development, UI/UX |
| Nghia6767 | UI/UX |
| Schmidley | AI evaluation, testing, hardware |
| Winter | Operations, logistics, testing |

Machisora Engine was developed as a university specialization project and continues as an independent software project.

---

<div align="center">

**MACHISORA ENGINE**

*Built for everyday assistance. Designed to evolve.*

Caeloria Studio · 2026

</div>
