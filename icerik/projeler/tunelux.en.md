---
baslik: Tunelux
ozet: A small VPN panel that manages Windscribe, WireGuard and DNS settings from one window and the GNOME top bar, and fixes the conflict with Tailscale.
sonuc: On my computer it replaced three separate apps and terminal commands
tur: Desktop app · GNOME extension · Open source
etiketler: Python, GTK 4, GNOME Shell, NetworkManager, WireGuard
rol: The problems came from my own setup; I decided which VPNs to manage and how, and how the top bar looks and behaves, and tested every release on my computer. Most of the code was written together with Claude.
---
## Problem

Because of the encrypted DNS I had turned on system-wide, Windscribe wouldn't connect; once that was fixed, Tailscale
and my remote desktop connections stopped working while the VPN was on. Every VPN had its own app and settings.

## What it does

- Turns Windscribe on and off through the official app's command-line tool, and WireGuard connections through
  NetworkManager; DNS can be chosen per connection.
- Sets up the rule that keeps traffic to the Tailscale network working while a VPN is on.
- A small extension in the GNOME top bar: click to toggle, right-click for the menu; three looks and positions.
- Warns before connecting if the WireGuard server's name is caught by a DNS block list.

![Top bar looks](tunelux-ust-bar.webp "The extension in the top bar")
