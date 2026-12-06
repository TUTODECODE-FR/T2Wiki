---
title: T2Wiki
summary: The learning wiki of the TUTODECODE association, published on the T2C Phantom network and readable offline.
logo: tutodecode.png
order: 5
status: In development
keywords: hors ligne, p2p, cours, logiciel libre
infobox:
  Developer: TUTODECODE association
  First release: 0.1 (December 2026)
  Written in: Python (generator), HTML, CSS
  Distribution: [[logiciel:t2c-phantom]] network, static files
  Type: Static wiki
  Languages: French, English
  License: GNU GPL v3 (code), CC BY-SA 4.0 (text)
  Repository: [GitHub](https://github.com/TUTODECODE-FR/T2Wiki)
---
## Overview
**T2Wiki** is the site you are reading. It describes each piece of the association's software like an encyclopedia article, lists every [[logiciel:t2decode]] course and explains core concepts in pages linked to each other.

## How it works
A small Python generator with no dependency turns Markdown files and the T2DECODE course catalogue into static HTML pages. The site uses no application server, no database and no external resource: it works [[hors-ligne|offline]], from a disk, a USB stick or the [[logiciel:t2c-phantom]] network, where it is published as a signed `.t2c` site.

The course index is rebuilt from the T2DECODE [[format-tdc|.tdc]] files: when a course is added to the app, it shows up in the wiki on the next build.

## Contributing
Each article is a Markdown file in the `content/` folder. Proposals go through a merge request, reviewed before publication. Links between pages are written `[[concept]]`, `[[logiciel:name]]` or `[[cours:id]]`, and the generator refuses to publish a broken link.

## License
Generator code under GNU GPL v3, text under CC BY-SA 4.0. Course pages quote the T2DECODE catalogue and stay under CC BY-NC-SA 4.0.
