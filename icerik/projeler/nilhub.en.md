---
baslik: nilHub
ozet: My personal watch list: the documentaries, YouTube shows, lessons and channels I follow, gathered on one page and arranged series by series, in order.
sonuc: Close to 340 channels, 30+ hand-picked series and my Trakt shows at one address
tur: Website · Personal project
etiketler: JavaScript, Node.js, YouTube, Trakt, Cloudflare Tunnel
not: Source code is private for now.
rol: I decided what goes in, which series sits where and in what order, and how the site looks; I add and edit the content myself from the admin panel. Most of the code was written together with Claude.
---
## Problem

What I watch was scattered: documentary series on YouTube were split across channels and playlists, with episodes
missing or out of order. Keeping up with hundreds of channels and remembering where I was in my shows were separate
chores.

## What it does

- Shows documentaries, shows and lessons **series by series**; each series opens with its own episode list and
  seasons, and the next episode starts when one ends. "Continue watching" keeps the latest ones.
- Fetches the latest videos of close to 340 YouTube channels, sorted into categories, every half hour. No YouTube API
  key is needed.
- Shows the shows and films on my Trakt account with posters and watch progress.
- I add content from an admin panel: pasting a YouTube or website link is enough, it finds the title and episodes.
  Every save can be undone, and an up-to-date list of everything on the site is always ready as CSV.
- Videos play without cookies by default; anyone can switch to playing with their YouTube account (4K, watch history)
  in the settings.

![Series player](nilhub-oynatici.webp "A series: episode list, next episode starts automatically")

## nilAkademi: English through documentaries

A small language-learning section inside nilHub ([akademi.nilhub.net](https://akademi.nilhub.net)). Each lesson is a
full documentary: every spoken sentence scrolls with the video in English and Turkish, and key phrases open on a card
with their meaning and a note the moment they are said. The Turkish line can be blurred and revealed only when needed;
at the end you review by flipping the cards, and there is a PDF booklet. It is non-profit; footage rights belong to
their owners.

## How it works

It runs on my own server as a single Node.js app with no dependencies. The app is only reachable from inside the
server; the site is served through Cloudflare Tunnel. The data lives in one file and is backed up every day.
