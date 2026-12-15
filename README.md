<!-- markdownlint-disable MD033 MD041 -->
<p align="center">
  <img src="./.github/action-ccstudio-ide_banner.png" alt="action-ccstudio-ide_banner" width="800" />
</p>

<p align="center">
  <a href="https://github.com/uoohyo/action-ccstudio-ide/actions/workflows/sync-versions.yml"><img src="https://img.shields.io/github/actions/workflow/status/uoohyo/action-ccstudio-ide/sync-versions.yml?branch=main&label=sync&logo=github-actions&style=flat-square" alt="Sync CCS Versions" /></a>
  <a href="https://github.com/uoohyo/action-ccstudio-ide/releases"><img src="https://img.shields.io/github/v/release/uoohyo/action-ccstudio-ide?logo=github&style=flat-square" alt="GitHub Release" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow?style=flat-square" alt="License: MIT" /></a>
  <a href="https://github.com/uoohyo/docker-ccstudio-ide/blob/main/docs/versions.md"><img src="https://img.shields.io/badge/CCS-v7.0--v21.0-red?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iI2ZmZiIgZD0iTTEyIDJDNi40OCAyIDIgNi40OCAyIDEyczQuNDggMTAgMTAgMTAgMTAtNC40OCAxMC0xMFMxNy41MiAyIDEyIDJ6bTAgMThjLTQuNDEgMC04LTMuNTktOC04czMuNTktOCA4LTggOCAzLjU5IDggOC0zLjU5IDgtOCA4eiIvPjwvc3ZnPg==&style=flat-square" alt="CCS Versions" /></a>
  <a href="https://hub.docker.com/r/uoohyo/ccstudio-ide"><img src="https://img.shields.io/docker/v/uoohyo/ccstudio-ide?label=docker-ccstudio-ide&logo=docker&sort=semver&style=flat-square" alt="Docker Image" /></a>
</p>
<!-- markdownlint-enable MD033 MD041 -->

The [action-ccstudio-ide](https://github.com/uoohyo/action-ccstudio-ide) GitHub Action provides an automated environment for building projects within the [Code Composer Studio](https://www.ti.com/tool/CCSTUDIO) from [Texas Instruments Inc.](https://www.ti.com/) This action facilitates continuous integration and delivery (CI/CD) for embedded projects, leveraging the robust features of [Code Composer Studio](https://www.ti.com/tool/CCSTUDIO), which is an integrated development environment (IDE) designed specifically for TI's microcontrollers and processors.

## Overview

This action uses Docker images from [docker-ccstudio-ide](https://github.com/uoohyo/docker-ccstudio-ide) that contain the CCS installer pre-extracted. The action automatically installs CCS and builds your project. Typical workflow time: **4–7 minutes** (3–5 min installation + 1–2 min build).

> **Note:** This action runs inside a Docker container and requires a **Linux** runner (e.g. `ubuntu-22.04`).

Supported CCS versions: **v7.0.0 – v20.5.1** (see [available versions](https://github.com/uoohyo/docker-ccstudio-ide/blob/main/docs/versions.md))

## Usage

To use this action in your workflow, add the following steps to your `.github/workflows` YAML file:

```yaml
name: Build Project with CCS IDE

on:
    push:
        branches: [ main ]
    pull_request:
        branches: [ main ]

jobs:
    build:
        runs-on: ubuntu-22.04
        steps:
        - uses: actions/checkout@v4
        - name: Build with Code Composer Studio IDE
          uses: uoohyo/action-ccstudio-ide@v20.5.0.00028
          with:
              project-path: 'Project/YourProjectName'
              project-name: 'YourProjectName'
              build-config: 'Debug'
              components: 'PF_C28'
```

## Selecting a CCS Version

The CCS version is determined by the **action tag** you specify. Each tag corresponds to a specific CCS version from [docker-ccstudio-ide](https://github.com/uoohyo/docker-ccstudio-ide).

### Version Tag Examples

```yaml
# Use a specific CCS version (recommended for reproducible builds)
- uses: uoohyo/action-ccstudio-ide@v20.5.0.00028

# Use the latest patch version within v20.5.0.x
- uses: uoohyo/action-ccstudio-ide@v20.5.0

# Use the latest minor version within v20.5.x
- uses: uoohyo/action-ccstudio-ide@v20.5

# Use the latest major version within v20.x
- uses: uoohyo/action-ccstudio-ide@v20
```

### Available Versions

See the full list of supported CCS versions in [docker-ccstudio-ide/docs/versions.md](https://github.com/uoohyo/docker-ccstudio-ide/blob/main/docs/versions.md) or check the [releases page](https://github.com/uoohyo/action-ccstudio-ide/releases).

## Inputs

### project-path (required)

The relative path from the repository root to the project directory. This path is resolved against the repository root (`/github/workspace`) inside the Docker container, so it must point to the folder containing the CCS project files (`.project`).

```yaml
with:
    project-path: 'path/to/your/project'
```

### project-name (required)

The `project-name` input specifies the name of the project within your Code Composer Studio workspace that you want to build. This name should exactly match the project name in CCS.

```yaml
with:
    project-name: 'ExampleProject'
```

### build-config (optional)

The `build-config` input determines which build configuration to use when compiling the project. Typical configurations include `Debug` or `Release`, but any custom configuration defined in your CCS project can be used.

```yaml
with:
    build-config: 'Release'  # Optional, defaults to 'Debug'
```

Default Value: If not specified, the build configuration defaults to `Debug`.

### components (optional)

Component selection is supported on **CCS v10 and above**. For CCS v9 and below, the installer does not support component selection — all product families are installed regardless of the `components` value.

When installing [Code Composer Studio](https://www.ti.com/tool/CCSTUDIO), you can choose from various [Texas Instruments Inc.](https://www.ti.com/) product families. Below is a list of installable product families:

| Product family    | Description                                                                  |
| ----------------- | ---------------------------------------------------------------------------- |
| PF_MSP430         | MSP430 ultra-low power MCUs                                                  |
| PF_MSP432         | SimpleLink™ MSP432™ low power + performance MCUs                             |
| PF_CC2X           | SimpleLink™ CC13xx and CC26xx Wireless MCUs                                  |
| PF_CC3X           | SimpleLink™ Wi-Fi® CC32xx Wireless MCUs                                      |
| PF_CC2538         | CC2538 IEEE 802.15.4 Wireless MCUs                                           |
| PF_C28            | C2000 real-time MCUs                                                         |
| PF_TM4C           | TM4C12x ARM® Cortex®-M4F core-based MCUs                                     |
| PF_PGA            | PGA Sensor Signal Conditioners                                               |
| PF_HERCULES       | Hercules™ Safety MCUs                                                        |
| PF_SITARA         | Sitara™ AM3x, AM4x, AM5x and AM6x MPUs (will also include AM2x for CCS 10.x) |
| PF_SITARA_MCU     | Sitara™ AM2x MCUs (only supported in CCS 11.x and greater)                   |
| PF_OMAPL          | OMAP-L1x DSP + ARM9® Processor                                               |
| PF_DAVINCI        | DaVinci (DM) Video Processors                                                |
| PF_OMAP           | OMAP Processors                                                              |
| PF_TDA_DRA        | TDAx Driver Assistance SoCs & Jacinto DRAx Infotainment SoCs                 |
| PF_C55            | C55x ultra-low-power DSP                                                     |
| PF_C6000SC        | C6000 Power-Optimized DSP                                                    |
| PF_C66AK_KEYSTONE | 66AK2x multicore DSP + ARM® Processors & C66x KeyStone™ multicore DSP        |
| PF_MMWAVE         | mmWave Sensors                                                               |
| PF_C64MC          | C64x multicore DSP                                                           |
| PF_DIGITAL_POWER  | UCD Digital Power Controllers                                                |

Multiple product families can be installed by separating their names with a comma in the `components` input:

```yaml
with:
    components: 'PF_MSP430,PF_CC2X'
```

### auto-import (optional)

When set to `true`, uses the `-ccs.autoImport` flag to automatically discover and import **all** CCS projects found under `project-path`. This is useful when your project has shared dependency projects in the same workspace.

```yaml
with:
    project-path: 'Workspace'
    project-name: 'YourProjectName'
    auto-import: 'true'
```

Default Value: `false` (imports only the single project at `project-path`).

## Known Warnings

### SLF4J

The following lines may appear in the action log during project import or build:

```text
SLF4J: Failed to load class 'org.slf4j.impl.StaticLoggerBinder'.
SLF4J: Defaulting to no-operation (NOP) logger implementation
SLF4J: See http://www.slf4j.org/codes.html#StaticLoggerBinder for further details.
```

This is a harmless warning from Eclipse's internal logging framework. It does not affect the build result and can be safely ignored.

## License

[MIT License](./LICENSE)

Copyright (c) 2024-2026 [uoohyo](https://github.com/uoohyo)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Release verification

See [release propagation and verification](docs/release-verification.md) for stage-specific readiness, manual recovery, and immutable tag behavior.

## Automatic downstream verification

The Docker documentation workflow sends a `repository_dispatch` after reading registry availability. This Action reconciles deployed full-version tags, Releases and aliases, updates its badge using successfully reconciled releases, then notifies the sample repository. Weekly and manual runs also reconcile missed notifications. A notification means verification was requested, not that the samples passed.

Set `PAT_TOKEN` with Contents write access to the sample repository for cross-repository notifications. The repository's `GITHUB_TOKEN` cannot write to a different repository. Notification failures fail the workflow and can be retried without moving valid full-version tags. Existing Action tags retain their source unless a maintainer uses the explicit selected refresh workflow and its backup ledger. An image digest change still causes the samples to revalidate that version.
