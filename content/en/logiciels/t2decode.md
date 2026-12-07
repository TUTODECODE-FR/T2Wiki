---
title: T2DECODE
summary: Free app to learn networking, Linux and cybersecurity, fully offline, with no account and no data collection.
logo: t2decode.png
order: 1
status: Available
keywords: hors ligne, cours, flutter, tdc, ollama, logiciel libre
infobox:
  Developer: TUTODECODE association
  First public release: 2026 (repository created on 7 April 2026)
  Latest release: 1.0.11
  Written in: Dart (Flutter)
  Platforms: Windows, macOS, Linux, Android
  Type: Offline learning app
  License: GNU GPL v3 (code), CC BY-NC-SA 4.0 (courses)
  Language: French
  Website: [tutodecode.org/t2decode](https://tutodecode.org/t2decode/)
  Repository: [GitHub](https://github.com/TUTODECODE-FR/T2DECODE)
---
## Overview
**T2DECODE** is the flagship app of the TUTODECODE association. It brings together everything needed to learn and practise technical IT in a single program, including in a classroom with no Internet access. It needs no account, shows no ads and sends no data: it is an [[hors-ligne|offline-first]] app.

## History
The public repository was created in April 2026. The app ships in successive releases (1.0.10, then 1.0.11 in December 2026). Courses, first stored in a JSON file, were rewritten in the [[format-tdc|.tdc format]], so anyone can write their own courses with [[logiciel:tdc-studio]].

## Features
| Module | Content |
| --- | --- |
| Courses | Networking, systems, Linux and security, with real cases and quizzes. See the [course index](../courses/index.html). |
| Simulations | Scan, ping, traceroute, attacks and defences, CTF practice, on synthetic data: no real scan is ever run. |
| Linux terminal | Practice terminal for [[linux|Linux]] commands and bash, without touching the system. |
| Tools | IPv4/IPv6 subnet calculator, chmod, cron, checksum verification. |
| Cryptography | AES, RSA and hash functions, step by step (see [[chiffrement|encryption]]). |
| Local assistant | Optional: if Ollama is installed on the computer, it answers from the courses. Nothing leaves the machine (see [[llm-local]]). |
| Your courses | Custom courses in the [[format-tdc|.tdc format]], written with [[logiciel:tdc-studio]]. |

The app can also receive courses over the [[logiciel:t2c-phantom]] network, at the address `cours.t2c`.

## Platforms
- **Windows 10/11** (64-bit): signed installer or portable version.
- **macOS 10.15+**: Mac App Store or notarized disk image.
- **Linux** (64-bit): Snap (`sudo snap install t2decode`) or .tar.gz archive.
- **Android 7.0+**: Google Play, F-Droid or APK.

All links are on [tutodecode.org/telecharger](https://tutodecode.org/telecharger/).

## License
The code is [[logiciel-libre|free software]] under the GNU GPL v3. Courses, quizzes, labs and sheets are under CC BY-NC-SA 4.0. The name and logo belong to the association: a modified version must use another name.

## Links
- [Main repository on GitHub](https://github.com/TUTODECODE-FR/T2DECODE)
- Mirrors: [GitLab](https://gitlab.com/tutodecode-org/T2DECODE), [SourceForge](https://sourceforge.net/projects/t2decode/)
- [Presentation on tutodecode.org](https://tutodecode.org/t2decode/)
