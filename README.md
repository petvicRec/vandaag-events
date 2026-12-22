# Vandaag events

The event list behind [Vandaag](https://petvicrec.github.io/vandaag/), a site that shows what to do each day in seven Dutch cities. The site reads `events.json` from the `main` branch, so a change here shows up on the site within a few minutes. The site itself lives in [petvicRec/vandaag](https://github.com/petvicRec/vandaag).

## The file

`events.json` is one object:

| Field | Meaning |
| --- | --- |
| `checked` | Date the list was last checked, `YYYY-MM-DD` |
| `first`, `last` | First and last day the site shows |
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
| `lang` | no | `en`, `nl`, `ar` or `it`, when the language matters |
| `addr` | no | Street address, used for the map link |
| `age` | no | Minimum age, such as `18+` |
| `sold` | no | `true` when sold out |
| `note` | no | One extra practical sentence |
| `closed` | no | Dates within the run when it is not on |
| `timeBy` | no | Different hours per date, such as `{"2026-12-25": "10:00–22:00"}` |

`art` is one of: `book`, `burst`, `candle`, `car`, `craft`, `curtain`, `disco`, `film`, `frame`, `glass`, `guitar`, `horn`, `keys`, `lights`, `mic`, `organ`, `palm`, `quiz`, `record`, `run`, `skate`, `stall`, `star`, `swan`, `talk`, `tent`, `tree`, `tulip`, `violin`, `wave`.

## Rules for updates

- Add an event only when its own page confirms the date, place and price.
- Write descriptions in your own words. Do not copy text from the source.
- Leave out anything you cannot confirm. Do not guess.
- After an update, set `checked` to that day and move `first` and `last` along.
