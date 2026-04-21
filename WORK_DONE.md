# Work Done

Date: 2026-04-08

## Changes made

1. Updated the `فعاليات المدرسة` items in the live SQLite database used by the local site.

- `يوم الكرامة` -> `https://www.facebook.com/reel/820098444460077`
- `يوم العيد` -> `https://www.facebook.com/reel/1260728479369120`
- `الحقول محاضرة` -> `https://www.facebook.com/reel/797560616721497`

2. Removed the episode card metadata row from the episodes listing page.

- Deleted the time and calendar display from:
  - `templates/episodes.html`

## Verification

- Confirmed the three school event entries render on:
  - `http://localhost:5000/episodes/school-events`
- Confirmed the Facebook reel link is present on the episode detail page.
- Confirmed the episode cards no longer show the clock/calendar metadata row.
