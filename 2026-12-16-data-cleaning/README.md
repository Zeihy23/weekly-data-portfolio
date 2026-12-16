# How often do patients miss appointments?

A clinic manager needs a November attendance report. The synthetic export contains repeated appointments and conflicting outcomes. Counting every row overstates missed visits.

**Result** · 18 missed visits out of 90 completed or missed appointments gives a **20.0% no-show rate**. Counting the eight repeated no-shows would raise that figure to 26 of 98, or 26.5%, with all other exclusions held constant.

## Reproduce the report

Run `python3 clean.py` in this folder. Python 3.8+ needs no extra packages. The script reads raw.csv, regenerates both outputs and checks row counts, unique IDs and whether a second cleaning pass changes anything.

| Output | Rows | Treatment |
| --- | ---: | --- |
| clean.csv | 100 | 72 completed, 18 no-shows and 10 cancellations. Cancellations stay in the file but are excluded from the rate. |
| review.csv | 13 | 8 repeats, 2 conflicting records, 1 impossible date, 1 missing ID and 1 unrecognized status. Original line numbers allow follow-up. |

Appointment IDs identify visits, not patients. Trim spaces and uppercase IDs. Interpret slash dates as US month/day/year and store dates as YYYY-MM-DD. Map status aliases before comparing rows. Keep one copy of identical normalized visits. When valid rows disagree, set the whole conflicting group aside. A103 needs confirmation from the scheduling team because the export lacks update timestamps.

## Try it yourself

In a copy of raw.csv, change A102 from pending to missed and rerun the script. Predict the new denominator first. Check for 101 clean visits, 12 rows in review and a rate of 19/91 (20.9%). Restore the original before sharing.

This is a simulated portfolio exercise. No patient data was used.
