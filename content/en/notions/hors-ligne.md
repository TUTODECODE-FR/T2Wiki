---
title: Offline-first
summary: Design principle stating that software must work fully without an Internet connection.
keywords: hors ligne, air-gap, souveraineté
---
## Definition
**Offline-first** software works entirely without Internet. A connection, when available, is only used for optional tasks such as updates. An **air-gapped** computer goes further: it has no network link to the outside at all.

## Why it matters
- **Equal access**: a classroom, a boarding school or a poorly covered area does not stop anyone from learning.
- **Privacy**: with no connection, no data leaves the machine and no tracking is possible.
- **Durability**: the software keeps working even if an online service shuts down.

## In practice
Everything the software needs ships with it: content, fonts, images, search engine. Exchanges between machines go through the local network or a [[pair-a-pair|peer-to-peer]] network rather than a remote server.

## In the TUTODECODE ecosystem
All of the association's software follows this principle: [[logiciel:t2decode]] works with no account or connection, its assistant relies on a [[llm-local|local language model]], [[logiciel:t2os]] fits on a USB stick, and [[logiciel:t2wiki]] is a static site readable from a disk.
