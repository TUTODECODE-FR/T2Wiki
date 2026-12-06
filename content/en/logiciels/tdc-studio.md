---
title: TDC Studio
summary: Visual editor to write, validate and sign courses in the .tdc format, readable in T2DECODE. Part of the TDC-SDK suite.
logo: tdc-studio.png
order: 2
status: Available
keywords: tdc, cours, signature, ed25519, logiciel libre
infobox:
  Developer: TUTODECODE association
  First release: 2026 (repository created on 15 August 2026)
  Latest release: 2.0.0.1 (TDC-SDK suite)
  Written in: Dart (Flutter)
  Platforms: macOS, Windows, Linux
  Type: Course editor (IDE)
  License: GNU GPL v3
  Format: [[format-tdc|.tdc (TDC DSL v2)]]
  Repository: [GitHub](https://github.com/TUTODECODE-FR/tdc-sdk)
---
## Overview
**TDC Studio** is the course editor of the TUTODECODE association. It lets a teacher, a trainer or a student write a course in the [[format-tdc|.tdc format]], check it, then share it so it opens in [[logiciel:t2decode]].

It is part of the **TDC-SDK suite**, which also contains the format specification, a command-line tool and a Visual Studio Code extension.

## History
The TDC-SDK repository was created in August 2026. The first suite (tdc-sdk 1.0.0) was followed by release 2.0.0.1, which goes with version 2 of the course language (TDC DSL v2).

## Features
- Guided form to create a course without knowing the syntax.
- Editor with line numbers and live syntax diagnostics.
- Ed25519 [[signature-numerique|cryptographic signing]] of courses.
- Picker with more than 250 icons.
- Learner preview identical to what T2DECODE shows.

## The TDC-SDK suite
| Item | Role |
| --- | --- |
| TDC Studio | Standalone visual editor. |
| `tdc` | Command-line tool: checks a course, shows its metadata and signature status, converts an old JSON file to .tdc v2. |
| VS Code extension | Highlighting, snippets and validation in Visual Studio Code. |
| `TDC_SPEC.md` | Formal grammar of .tdc v2. |

## Platforms
Native app for macOS (.app), Windows (.exe) and Linux, built with Flutter.

## License
[[logiciel-libre|Free software]] under the GNU GPL v3.

## Links
- [TDC-SDK repository on GitHub](https://github.com/TUTODECODE-FR/tdc-sdk)
- Mirror: [GitLab](https://gitlab.com/tutodecode-org/tdc-sdk)
