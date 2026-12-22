# Vandaag events

The event list behind [Vandaag](https://petvicrec.github.io/vandaag/), a site that shows what to do each day in seven Dutch cities. The site reads `events.json` from the `main` branch, so a change here shows up on the site within a few minutes. Other apps can read the same address: `https://raw.githubusercontent.com/petvicRec/vandaag-events/main/events.json`. The site itself lives in [petvicRec/vandaag](https://github.com/petvicRec/vandaag).

## The file

`events.json` is one object:

| Field | Meaning |
| --- | --- |
| `checked` | Date the list was last checked, `YYYY-MM-DD` |
| `first`, `last` | First and last day the site shows. Never more than two months apart |
| `yearly` | The big Dutch events that come back every year, see below |
| `events` | The list of events |

## One event

| Field | Needed | Meaning |
| --- | --- | --- |
| `id` | yes | Whole number, unique, never reused |
| `city` | yes | `amsterdam`, `rotterdam`, `den-haag`, `utrecht`, `groningen`, `eindhoven` or `maastricht` |
| `cat` | yes | `music`, `stage`, `night`, `kids`, `outdoors`, `art`, `market` or `talks` |
| `title`, `venue` | yes | Plain text |
| `start`, `end` | yes | `YYYY-MM-DD`. The same date for a one-day event |
| `time` | yes | `20:00`, `10:00–18:00`, or short text such as `Museum hours` |
| `price` | yes | `0` is free, a number is the lowest price in euros, `null` is a ticket with unknown price |
| `url` | yes | Page where the details can be checked |
| `kind` | yes | What it is in two or three words, such as `Stand-up comedy` |
| `about` | yes | One to three short sentences in plain English, in our own words |
| `art` | yes | Drawing on the card, see below |
| `until` | no | End time, such as `22:30` |
| `pick` | no | Makes it a recommendation. One or two sentences on why it is worth going |
| `lang` | no | `en`, `nl`, `ar` or `it`, when the language matters |
| `addr` | no | Street address, used for the map link |
| `lat`, `lon` | no | Coordinates of the venue, always together. Missing when the place is a whole beach, route or city centre |
| `age` | no | Minimum age, such as `18+` |
| `sold` | no | `true` when sold out |
| `note` | no | One extra practical sentence |
| `closed` | no | Dates within the run when it is not on |
| `timeBy` | no | Different hours per date, such as `{"2026-12-25": "10:00–22:00"}` |

`art` is one of: `book`, `burst`, `candle`, `car`, `craft`, `crown`, `curtain`, `disco`, `film`, `frame`, `glass`, `guitar`, `horn`, `keys`, `kite`, `lights`, `mic`, `mill`, `organ`, `palm`, `quiz`, `record`, `run`, `ship`, `skate`, `stall`, `star`, `swan`, `talk`, `tent`, `tree`, `tulip`, `violin`, `wave`.

## Yearly events

| Field | Needed | Meaning |
| --- | --- | --- |
| `title` | yes | English name |
| `local` | no | Dutch name |
| `city` | no | City as above, or `all` |
| `place` | yes | Where it is, as shown on the site |
| `start`, `end` | yes | Dates of the next edition |
| `expected` | no | `true` while the date is only an estimate from earlier years. The site then says it is not confirmed |
| `price`, `cost` | yes, no | `price` as above. `cost` is short text such as `Partly free`, used when `price` is `null` |
| `art`, `about`, `url` | yes | As above |

## Choosing picks

- Weekends come first, plus New Year’s Eve and New Year’s Day.
- Choose one to three per city per weekend. Prefer free events, traditions and events that come back every year.
- Never pick a sold-out event, and remove `pick` when one sells out.
- The site puts free picks first by itself.

## Rules for updates

- Add an event only when its own page confirms the date, place and price.
- Write descriptions in your own words. Do not copy text from the source.
- Leave out anything you cannot confirm. Do not guess.
- When a yearly event is over, move it to its next edition. Set `expected` until the organiser confirms the date.
- After an update, set `checked` to that day and move `first` and `last` along. Look two months ahead at most. Only `yearly` goes further.
- Run `python3 check.py` before every push. It must print `OK`.

## Sources

Most events come from the public listing pages of [Evenitto](https://evenitto.com), and the big ones from the organisers’ own pages. Every event links to its source in `url`. Some coordinates come from OpenStreetMap, © OpenStreetMap contributors, under the [Open Database Licence](https://www.openstreetmap.org/copyright).
