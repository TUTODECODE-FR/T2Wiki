---
title: Local language model
summary: Conversational artificial intelligence that runs entirely on the user's computer, with no online service.
keywords: ollama, ia, llm
---
## Definition
A **language model** (LLM) is an artificial-intelligence program trained to produce text. A **local** model runs on the user's own computer instead of a remote server: questions never leave the machine.

## Tools
**Ollama** is free software that downloads and runs open models (Llama, Mistral, Qwen, Phi…) and exposes them through a small HTTP interface on the computer itself (`localhost`).

## Strengths and limits
- **Privacy** and [[hors-ligne|offline]] use once the model is installed.
- Small models fit on an ordinary computer but answer less well than large ones; they can be wrong.

## In the TUTODECODE ecosystem
The optional assistant of [[logiciel:t2decode]] uses Ollama when it is installed, and answers from the app's courses.
