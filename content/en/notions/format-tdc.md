---
title: .tdc format
summary: Text language designed by TUTODECODE to write interactive courses, with chapters, code samples and quizzes.
keywords: tdc, dsl, cours
---
## Definition
A **.tdc** file (*TUTODECODE Course DSL*) describes a course as readable text. The current language version is **v2**. A course has a title, a description, a level, a duration, keywords and **modules** (chapters); each module can hold Markdown text, code blocks and questions.

## Example
```
tdc-version: 2
type: course

course "my-course" {
  title: "My first course"
  level: "beginner"
  duration: "1h"

  module "intro" {
    title: "Introduction"
    content: """
The chapter text, in Markdown.
"""
  }
}
```

## Tools
- [[logiciel:tdc-studio]] to write a course in a graphical interface.
- The `tdc` command-line tool to check a file.
- An Ed25519 [[signature-numerique|signature]] proves where a course comes from.

## In the TUTODECODE ecosystem
[[logiciel:t2decode]] courses are written in this format, and [[logiciel:t2wiki]] builds its [course index](../courses/index.html) straight from these files.
