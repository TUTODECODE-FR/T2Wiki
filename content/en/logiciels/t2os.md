---
title: T2OS
summary: Minimal operating system on a USB stick, based on Debian, bundling TUTODECODE software to follow a course on any PC.
logo: t2os.png
order: 4
status: In preparation
keywords: linux, debian, hors ligne, logiciel libre
infobox:
  Developer: TUTODECODE association
  First release: Alpha prototype 0.1 (repository created on 27 August 2026)
  Base: Debian 12 (bookworm)
  Build: live-build
  Platform: x86-64 PC, boots from USB
  Type: Live [[linux|Linux]] operating system
  License: To be decided (GPL v3 considered)
  Status: In preparation, no downloadable image yet
---
## Overview
**T2OS** is a free, minimal operating system designed for a USB stick. The idea: plug the stick in, boot any PC, and find T2DECODE, TDC Studio, T2C Phantom and the tools needed to follow a course.

## History
The project started in August 2026 as an alpha prototype (0.1). Debian 12 was chosen as the base for its stability, its wide package choice and the ease of building live images with `live-build`.

## Principles
- **USB first**: bootable live system, with data persistence on a `t2os-rw` partition.
- **TUTODECODE suite** included: [[logiciel:t2decode]], [[logiciel:tdc-studio]] and the `tdc` tool.
- **Only useful apps**: terminal, editor, browser, document viewer, light network tools.
- **No bloat**: no games, no heavy suites, no forced cloud (see [[hors-ligne|offline-first]]).
- **TUTODECODE black and beige** visual identity.

## Current status
| Item | Status |
| --- | --- |
| Live USB image | Build it yourself with `live-build` |
| Persistence | Supported |
| T2DECODE, TDC Studio | Sources included, built by `t2os-build-apps` |
| `tdc` tool | Ready to use |
| T2C Phantom | Reserved slot |

T2OS is **not downloadable yet** as an image: the repository provides the build chain to generate the ISO yourself.

## License
To be decided, with the [[logiciel-libre|GPL v3]] considered to match T2DECODE and TDC Studio.
