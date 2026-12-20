---
baslik: NilTab
ozet: A Chrome, Brave and Firefox extension that turns the browser's new tab into a start panel with the time, prayer times, weather, calendar and the sites I use most.
sonuc: The day's plan at a glance in every new tab; no data leaves the device
tur: Browser extension · Open source
etiketler: JavaScript, Chrome Extension (MV3), Firefox, Open-Meteo, Diyanet API
rol: I decided what goes on the panel, where and how, and the design; I tested every release in daily use. Most of the code was written together with Claude.
---
## Problem

The things I check most during the day (the time, the next prayer time, the weather, my calendar) were spread across
separate sites and apps. Meanwhile the browser's empty new tab opened hundreds of times a day and did nothing.

## What it does

- **Prayer times:** official Diyanet times (or Aladhan outside Turkey) with a to-the-second countdown to the next one.
- **Weather:** current conditions, hourly and 7-day forecast from Open-Meteo.
- **Calendar:** Google Calendar syncs through its "secret address in iCal format" without making the calendar public;
  recurring events and time zones are handled.
- **Sites as tabs:** any site can open inside the panel; a vertical side dock switches between them, and two sites can
  be shown side by side.
- Whiteboard, focus mode, four themes, your own image or video as the background; Turkish, English, German, Russian and
  Macedonian.
- No account, ads or analytics; all settings stay in the browser.

![The NilTab bar and dock over a website](niltab-dock.webp "Time, weather and prayer-time bar over an open site, with the dock on the left")

## How it works

Plain HTML, CSS and JavaScript with no framework or build step. The extension replaces the new tab page; the bar and
dock drawn over other sites live in a separate Shadow DOM so the page's styles cannot affect them. Diyanet's API cannot
be called directly from the browser, so there is a small dependency-free Node.js proxy. Releases are published to
GitHub automatically from tags.

## Coming soon: NilTab TV

The same panel for Android TV / Google TV: a launcher that works as the TV's home screen, showing a large clock, the
Hijri date, prayer times, weather and the apps you pick and order. Still in development.
