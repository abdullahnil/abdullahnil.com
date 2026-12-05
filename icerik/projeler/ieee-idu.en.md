---
baslik: IDU IEEE Student Branch website
ozet: I reviewed the branch's old website, which had security problems, and turned it into a serverless, bilingual site; certificates can be verified without a server.
sonuc: No server or database; updating it is as easy as adding a file
tur: Website
etiketler: Python, Static site, Web Crypto, Cloudflare Pages
rol: Reviewing the old site, deciding to rebuild it, the content structure and publishing are mine. The review and most of the code were done together with Claude.
---
## Problem

The site a friend from the branch had put a lot of work into had hard-coded passwords, file uploads that could inject
code into pages, and server errors on a few pages. Maintaining a server was also a burden for a student club.

## What was done

- The site was rebuilt as a static site, keeping the old content and design ideas.
- Events, team and announcements live in simple files; adding an announcement means adding a file.
- Turkish and English on the same page.
- Serverless certificate verification: records are stored encrypted with the certificate number, and are decrypted
  in the browser when a visitor enters the number.
