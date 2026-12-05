---
baslik: Drivux
ozet: A Google Drive client for Linux. It mounts Drive as a disk in Files and keeps chosen folders in two-way sync, with a setup wizard.
sonuc: On my own Drive, scanning all folders went from 6 minutes to 0.5 seconds
tur: Desktop app · Open source
etiketler: Python, GTK 4, libadwaita, rclone, systemd
rol: The need, the interface and feature decisions, daily use and testing are mine; I noticed the slowness on my own Drive and tracked it with measurements. Most of the code was written together with Claude.
---
## Problem

Google has no official Drive app for Linux. rclone does the job very well, but setting it up means the command line,
config files and systemd services. I wanted to see my Drive in the Files app without the hassle.

## What it does

- Setup wizard: connects the Google account in the browser, optionally with your own Google client ID.
- Drive shows up as a disk in Files; chosen folders sync both ways in the background.
- Top bar icon, update notifications, `.rpm` and `.deb` packages, English and Turkish interface.

## Speeding it up

While using it I noticed Files freezing in deep folders. My Drive had more than 10,000 folders up to 12 levels deep,
and the cache only read the first levels. Since version 1.6 the whole folder tree is cached after mounting, and
rclone giving up when it hits the shared Google quota is fixed by retrying. All 11,059 folders are now cached about
40 seconds after mounting, and walking the tree takes 0.5 seconds.

There is also a step-by-step [guide](https://drivux.abdullahnil.com/client-id) for setting up your own Google
client ID.
