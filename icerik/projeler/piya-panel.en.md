---
baslik: PIYA Observer Panel
ozet: A web panel that brings the monthly check-in process of the observer team at the association I volunteer for into one place: bookings, call notes, a pre-filled evaluation form and reminders.
sonuc: Built for 21 observers and 164 volunteers; currently used by me
tur: Web app · Volunteer project
etiketler: Google Apps Script, JavaScript, Google Calendar, Google Forms
not: Source code belongs to the association; names in the screenshots are made up.
rol: The idea, requirements, user flows and testing are mine; I worked out what was needed from the association's process and form, and found most bugs while using it. Most of the code was written together with Claude.
---
## Problem

I'm on the observer team of the Pi Youth Association. Every month each of us holds one-to-one calls with 7–8
volunteers serving abroad and then fills in a 28-page evaluation form; the deadline is the 25th. Bookings lived in a
calendar, notes somewhere else, the form in another tab and reminders on WhatsApp.

## What the panel does

- **Sign-in:** with a link sent to your email; no password, no Google permission screen. Not everyone on the team is
  technical, so this was the most important requirement.
- **Board:** the month's volunteers and their status (waiting for a booking, booked, form pending, submitted) and the
  days left until the deadline.
- **Bookings:** calls booked through the booking page land on the right volunteer's card automatically.
- **Call notes:** the same questions as the evaluation form; it warns when a critical situation is ticked.
- **Form:** the evaluation form opens pre-filled with the answers from the notes; the screenshot is added by hand.
- **Emails:** a booking invite at the start of the month, a reminder on the 20th, and (after confirmation) a request
  for a new time to volunteers who didn't show up.
- **Admin:** the whole team's month in one table; assigning volunteers between observers.

![Call notes window](piya-not.webp "Call notes: the same questions as the form")

![Admin tab](piya-yonetim.webp "Admin: each observer's month in one row (names are made up)")

## Under the hood

It runs on Google Sheets and Apps Script; no server or fees, and the data stays in the account where the panel is
installed. Before publishing we ran a security review and tested live that someone who isn't signed in cannot reach
the server functions.

## Status

The panel is in my own use for now. I'll talk to the association about moving it to their account, opening it to
the team, and later moving the evaluation form itself into the panel.
